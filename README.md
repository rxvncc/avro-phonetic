# Avro Phonetic

A lightweight m17n layout for typing Bangla on Linux with IBus or Fcitx 5. It uses phonetic rules alone, with no dictionary, suggestions or autocorrect.

If you already have the m17n add-on for your input framework, you only need the layout file.

**[Download the layout](https://raw.githubusercontent.com/rxvncc/avro-phonetic/main/bn-avro-phonetic.mim)** · [Installation guide](docs/install.md)

## Credits

[Mehdi Hasan Khan and the OmicronLab team](https://github.com/mugli/Avro-Keyboard) created Avro Phonetic. This is an independent project, unaffiliated with OmicronLab.

- The [phonetic rules](rules.json) and some [test cases](tests/cases.tsv) are adapted from Mehdi Hasan Khan’s [libavrophonetic](https://github.com/mugli/libavrophonetic/tree/1e2c2ae984b809a5df21c36997054425a35cd0da/rulebasedconv).
- Rifat Nabi’s [JAvroPhonetic](https://github.com/torifat/JAvroPhonetic) and [jsAvroPhonetic](https://github.com/torifat/jsAvroPhonetic) helped trace the history of the rules. The layout also follows [iAvro’s handling of periods and colons before digits](https://github.com/torifat/iAvro/commit/052e51b20c38ba7714286278f6fb861f3a0f77c3), requested by Rifat Nabi and implemented by Muhammad Mominul Huque.
- [butter-fly04’s avro-m17n](https://github.com/butter-fly04/avro-m17n) informed the design and provided tools for comparison testing. This project uses its own [layout generator](tools/generate.py).
- We compared the output with Sarim Khan’s [ibus-avro](https://github.com/sarim/ibus-avro) and [Okkhor](https://github.com/gulshan/okkhor). Thanks to everyone who documented the differences in [OpenBangla Keyboard discussion #495](https://github.com/OpenBangla/OpenBangla-Keyboard/discussions/495).

[Rule history](docs/history.md) · [Development guide](docs/development.md) · [MIT License](LICENSE.txt)
