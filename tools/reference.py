"""Build the two Markdown references and emit their examples for m17n/keys.c."""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data/rules.json").read_text(encoding="utf-8"))
patterns = data["patterns"]
cases = {}


def keys(sequence, result):
    if cases.setdefault(sequence, result) != result:
        raise ValueError(f"Conflicting results for {sequence!r}")
    if "`" in sequence:
        return "<code>" + sequence.replace("`", "&#96;") + "</code>"
    return f"`{sequence}`"


def inputs(sequences, result):
    return ", ".join(keys(s, result) for s in sequences)


def table(header, rows):
    def line(row):
        return "| " + " | ".join(row) + " |"

    return "\n".join([line(header), line(["---"] * len(header)), *map(line, rows)])


def examples(pairs):
    return table(["Input", "Output"], ((keys(k, v), v) for k, v in pairs))


def direct(sequences, extra=()):
    return examples([(s, patterns[s]) for s in sequences.split()] + list(extra))


def vowels():
    rows = []
    for letter, group in zip("অআইঈউঊঋএঐওঔ", "o a i I/ee u/oo U rri e OI O OU".split()):
        seqs = group.split("/")
        sign = patterns[seqs[0]]
        rows.append([letter, inputs(seqs, letter), "◌" + sign if sign else "—",
                     inputs(["k" + s for s in seqs], "ক" + sign), "ক" + sign])
    return table(["Vowel", "Input", "Sign", "After ক", "Output"], rows)


def mappings(outputs):
    rows = []
    for result in outputs:
        seqs = [k for k, v in patterns.items() if v == result]
        rows.append([result, inputs(sorted(seqs, key=lambda s: (s.lower(), s != s.lower())), result)])
    return table(["Output", "Input"], rows)


def transliteration():
    sensitive = " ".join(data["case_sensitive"])
    return f"""# Transliteration

Read each input as a complete sequence of keystrokes.
Case matters for `{sensitive}`. For example, `kSh` gives ক্ষ and `ksh` gives কশ.

[Vowels](#vowels) · [Consonants and signs](#consonants-and-signs) · [Conjuncts](conjuncts.md) · [Unsupported conjuncts](conjuncts.md#unsupported-conjuncts) · [Digits](#digits) · [Punctuation](#punctuation)

## Vowels

The same keys can produce a letter on its own or a vowel sign after a consonant.
The dotted circle marks where the consonant goes. The inherent vowel অ has no sign.

{vowels()}

### Vowels in context

After a vowel, `a` can add য়া and `o` can produce ও. A longer match such as
`oo` takes precedence over two separate keys.

{examples([("ia", "ইয়া"), ("aa", "আআ"), ("ao", "আও"), ("oo", "উ"),
            ("aZ", "অ্যা"), ("oZ", "অ্য"), ("koZ", "কঅ্য"), ("hrri", "হৃ")])}

### Explicit vowel signs

A trailing backtick selects the sign directly. The dotted circle is a placeholder.
The sequence {keys("o`", "")} produces no character.

{table(["Sign", "Input"], (["◌" + patterns[s + "`"], keys(s + "`", patterns[s + "`"])]
    for s in "a i I ee u oo U rri e OI O OU".split()))}

## Consonants and signs

{mappings("কখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলশষসহড়ঢ়য়ৎংঃঁ")}

### Reph and phala

A leading `rr` before a consonant can form reph (রেফ). After a consonant,
`r`, `w`, and `y` or `Z` can form র-ফলা, ব-ফলা and য-ফলা respectively.
On its own, {keys("Z", "্য")} produces ◌্য. The dotted circle marks the missing base.
The distinction between `rrz` (র্য) and `ry` (র‍্য) is a zero-width joiner
(U+200D) after র in the second form. The same joiner appears in `rZ`.

{examples([("rrk", "র্ক"), ("rrz", "র্য"), ("kr", "ক্র"), ("kw", "ক্ব"), ("ky", "ক্য"), ("kZ", "ক্য"),
            ("kry", "ক্র্য"), ("krZ", "ক্র্য"), ("rr", "রর"), ("krr", "ক্রর"),
            ("ry", "র‍্য"), ("rZ", "র‍্য"), ("rry", "রর‍্য"), ("rrZ", "রর‍্য")])}

### Other contextual forms

At the start of a sequence, `y`, `w` and `x` behave differently from their
forms after a letter. A digit also acts as a boundary for `y`.
Both `kx` and `kkh` produce ক্ষ. Adding `r` gives ক্ষর and ক্ষ্র respectively.

{examples([("y", "ইয়"), ("ay", "আয়"), ("2y", "২ইয়"), ("2Y", "২য়"),
            ("w", "ও"), ("wa", "ওয়া"), ("aw", "আও"), ("x", "এক্স"), ("ax", "আক্স"), ("kxr", "ক্ষর"), ("kkhr", "ক্ষ্র")])}

### The ng sequence

`ng` alone gives ং. A following vowel can change the entire sequence to a form of ঙ্গ.

{direct("ng ngo nga ngi ngI ngu ngU nge ngOI ngO ngOU")}

### Sequences with separate letters

These inputs have dedicated spellings in the rules. The first two letters
stay separate even where a shorter match would join them.

{direct("Ngr NGr ngr ksh lgh lkh lph mpl nsh psh")}

## Digits

{table(["Input"] + [keys(d, patterns[d]) for d in data["digits"]],
       [["Output"] + [patterns[d] for d in data["digits"]]])}

## Punctuation

A period or colon immediately before a digit stays literal. Two periods produce
two danda characters. Three periods stay literal.

{direct(". .. ... .` : :` ^` , $", [(".5", ".৫"), ("12:30", "১২:৩০")])}

### Separators and hasanta

A backtick ({keys("`", "")}) on its own emits nothing. Between letters it can interrupt a match.
Two commas ({keys(",,", "্‌")}) insert a hasanta (U+09CD) followed by a zero-width non-joiner
(U+200C), which keeps the following consonant separate.

{examples([("amra", "আম্রা"), ("am`ra", "আমরা"), ("km", "কম"), ("k,,m", "ক্‌ম")])}

[Conjuncts](conjuncts.md) · [Rule history](history.md) · [README](../README.md)
"""


# Additional spellings from the inventories cited below and selected reph
# and phala combinations. The native test runner checks each spelling.
COMBINATIONS = """
ক্ট্র kTr
ক্ত্ব ktw
ক্ত্র ktr
ক্ব kw
ক্য kZ ky
ক্র kr
ক্র্য kry krZ
ক্ষ্ব kShw kkhw kxw
ক্ষ্য kShZ kShy kkhZ kkhy kxZ kxy
ক্ষ্র kShr kkhr
খ্য khZ khy
খ্র khr
গ্ন্য gnZ gny
গ্ব gw
গ্য gZ gy
গ্র gr
ঘ্য ghZ ghy
ঘ্র ghr
ঙ্ক্য NgkZ Ngky nkZ nky
ঙ্ক্র Ngkr nkr
ঙ্গ্য NggZ Nggy
ঙ্ঘ্য NgghZ Ngghy
ঙ্ঘ্র Ngghr
চ্ছ্ব cchw
চ্ছ্র cchr
চ্ব cw
চ্য cZ cy
চ্র cr
ছ্য chy
ছ্র chr
জ্জ্ব jjw
জ্ব jw
জ্য jZ jy
জ্র jr
ঝ্র jhr
ট্ট্র TTr
ট্ব Tw
ট্য TZ Ty
ট্র Tr
ঠ্য Thy
ড্য DZ Dy
ড্র Dr
ঢ্য DhZ Dhy
ঢ্র Dhr
ণ্ট্র NTr
ণ্ড্য NDZ NDy
ণ্ড্র NDr
ণ্ব Nw
ণ্য NZ Ny
ত্ত্ব ttw
ত্ব tw
ত্ম্য tmZ tmy
ত্য tZ ty
ত্র tr
ত্র্য try trZ
থ্ব thw
থ্য thZ thy
থ্র thr
দ্দ্ব ddw
দ্দ্র ddr
দ্ধ্ব ddhw
দ্ব dw
দ্ভ্র dbhr dvr
দ্য dZ dy
দ্র dr
ধ্ব dhw
ধ্য dhZ dhy
ধ্র dhr
ন্ট্র nTr
ন্ড্র nDr
ন্ত্ব ntw
ন্ত্য ntZ nty
ন্ত্র ntr
ন্ত্র্য ntry
ন্দ্ব ndw
ন্দ্য ndZ ndy
ন্দ্র ndr
ন্দ্র্য ndry ndrZ
ন্ধ্য ndhZ ndhy
ন্ধ্র ndhr
ন্ব nw
ন্য nZ ny
প্য pZ py
প্র pr
ফ্য fy phy
ফ্র fr phr
ব্দ্র bdr
ব্য bZ by
ব্র br
ভ্য bhZ bhy vZ vy
ভ্র bhr vr
ম্প্র mpr
ম্ফ্র mfr mphr
ম্ব mw
ম্ভ্র mbhr mvr
ম্য mZ my
ম্র mr
য্য zZ zy
র্ক rrk
র্ক্য rrkZ rrky
র্খ rrkh
র্খ্য rrkhZ rrkhy
র্গ rrg
র্গ্য rrgy
র্গ্র rrgr
র্ঘ rrgh
র্চ rrc
র্ছ rrch
র্জ rrj
র্ঝ rrjh
র্ট rrT
র্ড rrD
র্ণ rrN
র্ত rrt
র্ত্য rrty
র্থ rrth
র্থ্য rrthy
র্দ rrd
র্দ্ধ rrddh
র্দ্র rrdr
র্ধ rrdh
র্ধ্ব rrdhw
র্ন rrn
র্প rrp
র্ফ rrph
র্ব rrb
র্ব্য rrby
র্ভ rrbh
র্ম rrm
র্ম্য rrmy
র্য rrz
র্ল rrl
র্শ rrsh
র্শ্ব rrshw
র্ষ rrSh
র্স rrs
র্হ rrh
ল্ড্র lDr
ল্ব lw
ল্য lZ ly
শ্ব Sw shw
শ্য SZ Sy shZ shy
শ্র Sr shr
ষ্ক্র Shkr
ষ্ট্য ShTZ ShTy
ষ্ট্র ShTr
ষ্ঠ্য ShThZ ShThy
ষ্প্র Shpr
ষ্ফ্র Shfr Shphr
ষ্ব Shw
ষ্য Shy
স্ক্র skr
স্ট্র sTr
স্ত্ব stw
স্ত্য stZ sty
স্ত্র str
স্ত্র্য stry
স্থ্য sthZ sthy
স্প্র spr
স্ফ্র sfr sphr
স্ব sw
স্য sZ sy
স্র sr
হ্ব hw
হ্য hZ hy
হ্র hr
ড়্য Ry RZ
"""


def gaps():
    # The middle column records a candidate to test, not a suggested mapping.
    rows = []
    for target, sequence, output in [
        ("ক্ন", "kn", "কন"), ("ক্ম", "km", "কম"), ("গ্গ", "gg", "জ্ঞ"),
        ("গ্দ", "gd", "গদ"), ("চ্ন", "cn", "চন"), ("ড্ম", "Dm", "ডম"),
        ("ন্জ", "nj", "ঞ্জ"), ("ম্ত", "mt", "মত"), ("ম্দ", "md", "মদ"),
        ("ল্দ", "ld", "লদ"), ("ল্ফ", "lph", "লফ"),
    ]:
        rows.append([target, keys(sequence, output), output])
    return table(["Target", "Input tested", "Actual output"], rows)


def conjuncts():
    groups = defaultdict(lambda: defaultdict(list))
    for seq, result in patterns.items():
        # The standalone form of x is এক্স.
        if seq != "x" and re.fullmatch("[ক-হড়ঢ়য়](্[ক-হড়ঢ়য়])+", result):
            groups[result[0]][result].append(seq)
    for line in COMBINATIONS.strip().splitlines():
        result, *seqs = line.split()
        groups[result[0]][result].extend(seqs)

    sections = []
    for initial in sorted(groups):
        rows = []
        for result, seqs in sorted(groups[initial].items()):
            parts = result.split("্")
            composition = "্ + ".join(parts)
            spellings = sorted(seqs, key=lambda s: (len(s), s.lower(), s != s.lower()))
            rows.append([result, composition, inputs(spellings, result)])
        sections.append("## " + initial + "\n\n" +
                        table(["Conjunct", "Composition", "Input"], rows))

    index = " · ".join(f"[{c}](#{c})" for c in sorted(groups))
    intro = f"""# Conjuncts (যুক্তবর্ণ)

Find a conjunct by its first consonant. Each input produces the complete
conjunct on its own. A comma separates alternative spellings.

{index}

[Unsupported conjuncts](#unsupported-conjuncts)

For example, `kt` gives ক্ত and `ktr` gives ক্ত্র. Case matters for `kSh` (ক্ষ)
and `ksh` (কশ). For forms that depend on surrounding letters, see
[Reph and phala](transliteration.md#reph-and-phala).

"""
    notes = f"""## Coverage and sources

The tables include every standalone consonant conjunct with a dedicated
[rule](../data/rules.json), plus selected combinations of rules. They do not
exhaust every possible combination. Vowel signs are covered in the
[transliteration chart](transliteration.md#vowels).

We checked the inputs in OmicronLab’s [Bangla Typing with Avro Phonetic][avro]
(2011, pp. 14–17) against this layout and compared the repertoire with
Solaiman Karim’s [Bangla Unicode Conjunct List][ekushey]. The tables follow
the text this layout actually produces.

The guide also lists {keys("hrri", "হৃ")} for হৃ. We cover it under
[vowels](transliteration.md#vowels-in-context) because it consists of হ and a vowel sign.

## Unsupported conjuncts

This layout does not support the following 11 conjuncts from the Ekushey list.
The last column shows what the tested keys produce instead.

The Avro guide lists {keys("km", "কম")} for ক্ম. This layout keeps ক and ম
separate, following the [Java, JavaScript and Go rules](history.md#why-km-produces-কম).

{gaps()}

[avro]: https://www.omicronlab.com/download/pdf/Bangla%20Typing%20with%20Avro%20Phonetic.pdf#page=14
[ekushey]: https://ekushey.org/wp-content/uploads/2022/08/Bangla_Conjunction_Lists.pdf

[Transliteration](transliteration.md) · [README](../README.md)
"""
    return intro + "\n\n".join(sections) + "\n\n" + notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--cases", action="store_true", help="check and print test cases")
    args = parser.parse_args()
    pages = {"transliteration": transliteration(), "conjuncts": conjuncts()}
    missing = patterns.keys() - cases.keys()
    if missing:
        raise SystemExit(f"Undocumented patterns: {sorted(missing)}")
    for name, content in pages.items():
        path = ROOT / "docs" / (name + ".md")
        if args.check or args.cases:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Run python3 tools/reference.py to update {name}.md")
        else:
            path.write_text(content, encoding="utf-8")
    if args.cases:
        for sequence, result in cases.items():
            print(sequence, result, sep="\t")


if __name__ == "__main__":
    main()
