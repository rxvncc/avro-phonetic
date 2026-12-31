import rules from "../data/rules.json" with { type: "json" };

// Keep longest-match precedence independent of the order in the JSON file.
const tokens = new Map();
for (const token of Object.keys(rules.patterns)) {
  const first = token[0];
  if (!tokens.has(first)) tokens.set(first, []);
  tokens.get(first).push(token);
}
for (const group of tokens.values()) {
  group.sort((a, b) => b.length - a.length);
}

function fold(letter) {
  const lower = letter.toLowerCase();
  return rules.case_sensitive.includes(lower) ? letter : lower;
}

function accepts(test, key) {
  if (test.startsWith("!")) return !accepts(test.slice(1), key);

  // Digits count as both numbers and punctuation. Missing keys are boundaries.
  switch (test) {
    case "punctuation": return !key || !/[a-zA-Z]/.test(key);
    case "vowel": return !!key && rules.vowels.includes(key.toLowerCase());
    case "consonant": return !!key && rules.consonants.includes(key.toLowerCase());
    case "number": return !!key && rules.digits.includes(key);
    default: return key === test;
  }
}

function replacement(token, prev, next) {
  for (const clause of rules.conditions[token] ?? []) {
    if (clause.prev && !clause.prev.every(test => accepts(test, prev))) continue;
    if (clause.next && !clause.next.every(test => accepts(test, next))) continue;
    return clause.emit;
  }
  return rules.patterns[token];
}

/** Convert a sequence of Avro Phonetic keys to Bangla Unicode text. */
export function transliterate(input) {
  if (typeof input !== "string") throw new TypeError("Expected a string");
  const keys = input.replace(/[A-Z]/g, fold);
  let output = "";
  for (let i = 0; i < keys.length;) {
    const token = tokens.get(keys[i])?.find(t => keys.startsWith(t, i));
    if (!token) {
      output += input[i++];
      continue;
    }

    // Context comes from adjacent input keys, even when a token emits nothing.
    const end = i + token.length;
    output += replacement(token, keys[i - 1], keys[end]);
    i = end;
  }
  return output;
}
