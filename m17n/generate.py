#!/usr/bin/env python3
"""Compile data/rules.json to an m17n layout using only Python's standard library."""

import argparse
import itertools
import json
import string
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = ROOT / "m17n/bn-avro-phonetic.mim"


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key!r}")
        result[key] = value
    return result


class Rules:
    def __init__(self, data):
        self.patterns = data["patterns"]
        self.conditions = data["conditions"]
        self.classes = {
            "consonant": data["consonants"],
            "vowel": data["vowels"],
            "number": data["digits"],
        }
        self.alphabet = {}
        for ch in string.ascii_letters + string.digits + string.punctuation:
            folded = ch if ch.lower() in data["case_sensitive"] else ch.lower()
            self.alphabet.setdefault(folded, []).append(ch)

        for token in self.patterns:
            if not token or any(c not in self.alphabet for c in token):
                raise ValueError(f"unreachable pattern: {token!r}")
        for token, clauses in self.conditions.items():
            if token not in self.patterns:
                raise ValueError(f"unknown pattern: {token!r}")
            for clause in clauses:
                if set(clause) - {"prev", "next", "emit"} or "emit" not in clause:
                    raise ValueError(f"invalid condition on {token!r}: {clause}")
                for side in ("prev", "next"):
                    for test in clause.get(side, []):
                        self.accepts(test, "")

    def accepts(self, test, char):
        name = test.removeprefix("!")
        if name == "punctuation":
            # In classic Avro a digit is both numeric and a boundary.
            ok = not char.isalpha()
        elif name in self.classes:
            ok = bool(char) and char.lower() in self.classes[name]
        elif len(name) == 1 and name in self.alphabet:
            ok = char == name
        else:
            raise ValueError(f"unknown predicate: {test!r}")
        return not ok if test.startswith("!") else ok

    def lookup(self, token, left, right):
        for clause in self.conditions.get(token, []):
            if (all(self.accepts(t, left) for t in clause.get("prev", []))
                    and all(self.accepts(t, right) for t in clause.get("next", []))):
                return clause["emit"]
        return self.patterns[token]

    def states(self):
        # Two preceding keys can share a state if no left condition distinguishes them.
        tests = sorted({t for rules in self.conditions.values()
                        for rule in rules for t in rule.get("prev", [])})
        # Shifting back to init commits the text. Keep digits and escapes editable
        # even when their context is identical to the beginning of a word.
        names, state, sample = {}, {}, {"init": ""}
        for ch in sorted(self.alphabet):
            signature = tuple(self.accepts(test, ch) for test in tests)
            if signature not in names:
                name = f"s{len(names)}"
                names[signature] = name
                sample[name] = ch
            state[ch] = names[signature]
        return state, sample

    def transitions(self):
        state, sample = self.states()
        prefixes = {k[:n] for k in self.patterns for n in range(1, len(k) + 1)}
        maps = defaultdict(dict)

        def record(keys, token, following):
            # A longest match can leave keys pending. Replay them in the new state.
            consumed = len(token)
            outputs = defaultdict(list)
            for name, left in sample.items():
                text = self.lookup(token, left, following)
                if following and keys not in prefixes and text == self.lookup(token, left, ""):
                    continue
                outputs[text].append(name)
            for text, sources in outputs.items():
                route = (tuple(sources), state[token[-1]], len(keys) - consumed)
                for letters in itertools.product(*(self.alphabet[k] for k in keys)):
                    maps[route]["".join(letters)] = text

        for keys in sorted(prefixes):
            # An unfinished sequence such as kS (prefix of kSh) must still type correctly.
            token = keys
            while token and token not in self.patterns:
                token = token[:-1]
            if not token:
                raise ValueError(f"missing single-key fallback: {keys!r}")
            record(keys, token, keys[len(token):len(token) + 1])
            if keys == token and any("next" in c for c in self.conditions.get(token, [])):
                for ch in self.alphabet:
                    if keys + ch not in prefixes:
                        record(keys + ch, token, ch)
        return sample, maps


def undo_actions(states):
    """Replay a bounded suffix when a long composition is edited."""
    # m17n-lib 1.8.7 resets the whole input context on the 101st pass of
    # filter(). Each key here can take three passes, including lookahead.
    # @@ counts the current Backspace. Use native undo up to 33 typed keys.
    #
    # Record two alternating checkpoints at complete token boundaries. Each
    # stores a preedit mark, a key index and a state. With tokens up to five
    # keys long, checkpoints are 14..18 keys apart. Replaying from the older
    # one needs at most 18 + 13 keys, even if the last token used lookahead.
    names = [name for name in states if name != "init"]
    goto = [f"  (to-{s} (set dest {i}) (remember) (shift {s}))"
            for i, s in enumerate(names)]
    resume = [f"      ((= saved {i}) (shift {s}))" for i, s in enumerate(names)]
    return [
        "(macro", *goto,
        "  (remember",
        "    (cond ((>= (- @@ recent) 14)",
        "      (set recent @@)",
        "      (cond ((> keyA keyB) (set keyB @@) (mark markB) (set stateB dest))",
        "            (1 (set keyA @@) (mark markA) (set stateA dest))))))",
        "  (replay",
        # Discard Backspace and the previous input key, then re-read the tail.
        "    (pushback 2) (pop) (pop)",
        "    (set count (- @@ recent)) (pushback count)",
        "    (cond", *resume, "    ))", ")", "",
        "(map",
        "  (erase ((BackSpace)",
        "    (cond ((<= @@ 34) (undo))",
        # Leave enough keys to reevaluate the last token. Discard the newer
        # checkpoint because its output may be affected by the edit.
        "      ((& (> keyA 0) (> (- @@ keyA) 5) (<= (- @@ keyA) 32)",
        "          (| (< keyA keyB) (= keyB 0)))",
        "       (delete markA) (set saved stateA) (set recent keyA) (set keyB 0) (replay))",
        "      ((& (> keyB 0) (> (- @@ keyB) 5) (<= (- @@ keyB) 32))",
        "       (delete markB) (set saved stateB) (set recent keyB) (set keyA 0) (replay))",
        # Repeated deletion can reach the oldest checkpoint. Preserve the
        # remaining text and let the application handle further deletion.
        "      ((= @- -1) (undo 0))",
        "      (1 (shift init) (unhandle)))))",
    ]


def generate():
    rules = Rules(json.loads((ROOT / "data/rules.json").read_text("utf-8"), object_pairs_hook=unique))
    states, maps = rules.transitions()
    license_text = (ROOT / "LICENSE.txt").read_text("utf-8").strip()
    lines = [";; Avro Phonetic for Bangla. Generated from data/rules.json by m17n/generate.py.",
             ";; Rules adapted from mugli/libavrophonetic with numeric punctuation from iAvro.",
             *(";; " + line if line else ";;" for line in license_text.splitlines()),
             "", "(input-method bn avro-phonetic)",
             '(description "Avro Phonetic for Bangla. Transliteration only. Type ovro for অভ্র.")',
             "", *undo_actions(states)]
    branches = defaultdict(list)
    for i, ((sources, dest, replay), entries) in enumerate(sorted(maps.items())):
        name = f"m{i}"
        lines.append(f"  ({name}")
        for keys, text in sorted(entries.items()):
            lines.append(f"    ({json.dumps(keys)} {json.dumps(text, ensure_ascii=False)})")
        lines.append("  )")
        repeat = f" (pushback {replay})" if replay else ""
        for source in sources:
            branches[source].append(f"    ({name}{repeat} (to-{dest}))")
    lines.extend([")", "", "(state"])
    for name, example in states.items():
        lines.append(f"  ({name}  ;; " + (f"after {example}" if example else "start"))
        if name == "init":
            lines.append("    (t (set recent 0) (set keyA 0) (set keyB 0))")
        lines.extend(["    (erase)", *branches[name], "  )"])
    return "\n".join([*lines, ")", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the layout is stale")
    args = parser.parse_args()
    generated = generate().encode("utf-8")
    if args.check:
        if not LAYOUT.exists() or LAYOUT.read_bytes() != generated:
            raise SystemExit("Run python3 m17n/generate.py to update the layout")
    else:
        LAYOUT.write_bytes(generated)
