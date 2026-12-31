# Avro Phonetic for m17n

ইংরেজি অক্ষরে `ami banglay gan gai` লিখলে পাবেন **আমি বাংলায় গান গাই**।
IBus বা Fcitx 5-এর m17n অ্যাড-অন ইনস্টল থাকলে [এই ফাইলটি](bn-avro-phonetic.mim) ডাউনলোড করে `~/.m17n.d/` ফোল্ডারে রাখুন। লগ আউট করে আবার লগ ইন করুন। তারপর লেআউটটি বেছে নিন।

Type Bangla with Avro Phonetic on IBus or Fcitx 5. The entire layout is one file, [bn-avro-phonetic.mim](bn-avro-phonetic.mim). It transliterates exactly what you type. It has no dictionary, autocorrect, suggestions, learning or background service of its own.

## Start typing

1. Use the m17n add-on for your current input framework. On Fedora, install `ibus-m17n` for [IBus](https://github.com/ibus/ibus-m17n) or `fcitx5-m17n` for [Fcitx 5](https://github.com/fcitx/fcitx5-m17n) if it is missing.
2. Open the [layout file](bn-avro-phonetic.mim). On GitHub, choose **Download raw file**. Save it as `~/.m17n.d/bn-avro-phonetic.mim`. Create the directory if needed. From the folder containing the downloaded file, you can use the command below. The command replaces any existing file of the same name. If you use [butter-fly04’s layout](https://github.com/butter-fly04/avro-m17n), save a copy outside this directory first. Both layouts use the same m17n identifier.

   ```sh
   install -Dm644 bn-avro-phonetic.mim "$HOME/.m17n.d/bn-avro-phonetic.mim"
   ```

3. Log out and back in, then add the layout.
   - **GNOME with IBus** — In Settings → Keyboard → Input Sources, add **bn-avro-phonetic (m17n)** under Bangla or Bengali. Search for `avro` if needed. If a separate `(tb)` entry appears, choose `(m17n)` for plain typing.
   - **Fcitx 5** — Open Fcitx Configuration, search for **avro-phonetic (M17N)** and add it to your input group. Clear “Only Show Current Language” if the entry is hidden.
4. Switch to the new input source. Type `ovro` and press Space. You should see **অভ্র**.

You can use the same file with either framework. There is nothing to compile. To remove it, remove the input source, delete just that file and log out and back in.

## Typing tips

| Type | Result |
| --- | --- |
| `bangla` | বাংলা |
| `shikkha` | শিক্ষা |
| `amra` | আম্রা |
| `` am`ra `` | আমরা |
| `jhinuk` | ঝিনুক |
| `2Y` | ২য় |
| `3.14` | ৩.১৪ |
| `12:30` | ১২:৩০ |
| `.` | । |
| `` .` `` | . |

A backtick can separate a cluster or escape punctuation. Backspace undoes a keystroke during composition. If you keep deleting past the saved history of a very long word, the layout commits the remaining text and your application handles deletion.

Case matters for some letters. For example, `Jhinuk` gives জহিনুক and `2y` gives ২ইয়. See the [rule history](HISTORY.md) for differences from Windows Avro.

## Maintaining the layout

[Rules](rules.json) are the editable reference for this independent implementation. The [generator](tools/generate.py) translates them into standard m17n maps and states. Commit the generated file alongside any rule change so people can download it directly.

```sh
python3 tools/generate.py
python3 tools/generate.py --check
tests/check
```

Python 3.9+ can read the JSON, expand case variants and write the UTF-8 layout using just its standard library. IBus and Fcitx load the result through their existing m17n engines. The optional [typing tests](tests/cases.tsv) use a small C program to send keys to the real m17n library in a temporary home directory. On Fedora the test dependencies include `gcc`, `pkgconf-pkg-config`, `m17n-lib-devel` and `m17n-db`. Neither Python nor a compiler is needed to type.

## Credits and license

[Mehdi Hasan Khan and the OmicronLab team](https://github.com/mugli/Avro-Keyboard) created Avro Phonetic. This is an independent community implementation for m17n, unaffiliated with OmicronLab.

- **Rule data and examples.** The [phonetic rules](rules.json) and the first group of [typing examples](tests/cases.tsv) were adapted from Mehdi Hasan Khan’s [classic Go converter](https://github.com/mugli/libavrophonetic/tree/1e2c2ae984b809a5df21c36997054425a35cd0da/rulebasedconv). Its [MIT notice](https://github.com/mugli/libavrophonetic/blob/1e2c2ae984b809a5df21c36997054425a35cd0da/LICENSE) is preserved here and in the standalone layout.
- **Phonetic behavior.** Rifat Nabi’s [JAvroPhonetic](https://github.com/torifat/JAvroPhonetic) and [jsAvroPhonetic](https://github.com/torifat/jsAvroPhonetic) helped establish the history of disputed spellings. This layout independently implements the [iAvro punctuation behavior](https://github.com/torifat/iAvro/commit/052e51b20c38ba7714286278f6fb861f3a0f77c3) requested by Rifat Nabi and implemented by Muhammad Mominul Huque. It also follows iAvro’s [end-of-input matching behavior](https://github.com/torifat/iAvro/blob/645c505301e2cf8e761cf9c408c251b08a506235/Sources/Parsers/PatternMatcher.swift#L139-L155). The [iAvro credits](https://github.com/torifat/iAvro/blob/645c505301e2cf8e761cf9c408c251b08a506235/Credits.rtfd/TXT.rtf#L141) identify its license as MPL 1.1.
- **m17n implementation.** [butter-fly04’s avro-m17n](https://github.com/butter-fly04/avro-m17n/tree/3eddd1ebb937a110a89e3bc39d1b8b25d647b419) informed the design and supplied comparison tools for testing. This project generates its own layout from the rules above. The [GPLv3 port](https://github.com/butter-fly04/avro-m17n/blob/3eddd1ebb937a110a89e3bc39d1b8b25d647b419/LICENSE) and its test tools remain separate from this distribution.
- **Compatibility checks.** We compared results with Sarim Khan’s [ibus-avro](https://github.com/sarim/ibus-avro) and [Okkhor](https://github.com/gulshan/okkhor). Thanks to the participants in [OpenBangla Keyboard discussion #495](https://github.com/OpenBangla/OpenBangla-Keyboard/discussions/495) for documenting the differences that prompted this work.

This project is distributed under the [MIT License](LICENSE.txt). The linked projects retain their own licenses. See the [rule history](HISTORY.md) for the source revisions, decisions and test results.
