import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import test from "node:test";
import { transliterate } from "@rxvncc/avro-phonetic";

function checkCases(tsv) {
  for (const line of tsv.split(/\r?\n/)) {
    if (!line || line.startsWith("#")) continue;
    const [input, expected] = line.split("\t");
    assert.equal(transliterate(input), expected, JSON.stringify(input));
  }
}

test("shared regression cases", () => {
  checkCases(readFileSync(new URL("../data/cases.tsv", import.meta.url), "utf8"));
});

test("transliteration and conjunct references", () => {
  checkCases(execFileSync("python3", ["tools/reference.py", "--cases"], {
    cwd: new URL("../", import.meta.url),
    encoding: "utf8",
  }));
});

test("preserves existing Unicode, whitespace and unmatched characters", () => {
  assert.equal(transliterate(""), "");
  assert.equal(transliterate("বাংলা\tami\r\n🙂a!"), "বাংলা\tআমি\r\n🙂আ!");
  assert.equal(transliterate("ÉİK👩‍💻\u200c"), "ÉİK👩‍💻\u200c");
});

test("each call has independent input boundaries", () => {
  assert.equal(transliterate("k"), "ক");
  assert.equal(transliterate("a"), "আ");
  assert.equal(transliterate("ka"), "কা");
});

test("rejects non-string inputs", () => {
  for (const input of [null, undefined, 123, {}]) {
    assert.throws(() => transliterate(input), TypeError);
  }
});
