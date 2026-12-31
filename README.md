# Avro Phonetic

Type Bangla with an m17n layout on Linux or transliterate text in JavaScript. Both use the same phonetic rules, with no dictionary, suggestions or autocorrect.

[Transliteration chart](docs/transliteration.md) · [Conjuncts (যুক্তবর্ণ)](docs/conjuncts.md)

## Linux

Use the layout with IBus or Fcitx 5. If you already have the m17n add-on for your input framework, you only need the layout file.

**[Download the layout](https://raw.githubusercontent.com/rxvncc/avro-phonetic/main/m17n/bn-avro-phonetic.mim)** · [Installation guide](docs/install.md)

## JavaScript

The library is a dependency-free ES module with TypeScript declarations. From the repository root, import it directly.

```js
import { transliterate } from "./js/index.js";

transliterate("ami banglay gan gai"); // "আমি বাংলায় গান গাই"
transliterate("12:30"); // "১২:৩০"
```

Each call converts a complete string. Pass the whole key sequence together so the parser can recognize combinations such as `kh` → খ. Existing Bangla text and other non-ASCII characters pass through unchanged. Latin letters are treated as phonetic input.

Use a runtime that supports JSON imports with `with { type: "json" }`. For direct browser use, serve the repository over HTTP with JSON files served as `application/json`. The module loads the rules once and performs all conversion locally.

For npm installation from a local checkout, see the [development guide](docs/development.md#javascript).

## Credits

[Mehdi Hasan Khan and the OmicronLab team](https://github.com/mugli/Avro-Keyboard) created Avro Phonetic. This is an independent project, unaffiliated with OmicronLab.

- The [phonetic rules](data/rules.json) and some [test cases](data/cases.tsv) are adapted from Mehdi Hasan Khan’s [libavrophonetic](https://github.com/mugli/libavrophonetic/tree/1e2c2ae984b809a5df21c36997054425a35cd0da/rulebasedconv).
- Rifat Nabi’s [JAvroPhonetic](https://github.com/torifat/JAvroPhonetic) and [jsAvroPhonetic](https://github.com/torifat/jsAvroPhonetic) helped trace the history of the rules. The rules also follow [iAvro’s handling of periods and colons before digits](https://github.com/torifat/iAvro/commit/052e51b20c38ba7714286278f6fb861f3a0f77c3), requested by Rifat Nabi and implemented by Muhammad Mominul Huque.
- [butter-fly04’s avro-m17n](https://github.com/butter-fly04/avro-m17n) informed the design and provided tools for comparison testing. This project uses its own [layout generator](m17n/generate.py).
- We compared the output with Sarim Khan’s [ibus-avro](https://github.com/sarim/ibus-avro) and [Okkhor](https://github.com/gulshan/okkhor).

[Rule history](docs/history.md) · [Development guide](docs/development.md) · [MIT License](LICENSE.txt)
