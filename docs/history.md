# Which Avro Phonetic rules are here?

This layout follows the classic rules in [Mehdi Hasan Khan’s Go implementation][go], keeps iAvro’s two numeric punctuation rules and uses its later end-of-input behavior. The same keys can produce different text in the Windows application. The differences raised in [OpenBangla discussion #495][discussion] are useful tests of those choices.

## How to decide a change

Trace the particular rule across the original developers’ implementations. Prefer the latest intentional change to that rule, including a fix they requested and accepted. Check the diff, the author and the tests. A newer release date, code formatting or a port that omits an earlier fix is weak evidence of a reversal. Proposals alone do not change the layout.

Where intent is unclear, keep the behavior shared by the later Avro implementations and record the uncertainty. In particular, no explicit decision to drop `km` was found. These are choices for this independent project. They do not establish an official Avro specification.

## What changed and when

Dates below use each Git commit’s author date. Issue dates use UTC.

- **2010-10-01 to 2010-12-30.** Mehdi Hasan Khan’s [Windows import][win-start] already joined `km` and handled `oZ` in context. He added a [JoNukta setting][jo] and [updated the converter][win-update]. The [default setting][jo-default] makes capital `J` behave like lowercase `j` for the examples below.
- **2011-10-27 to 2011-10-28.** Rifat Nabi’s [Java configuration][java-config] and [case-handling fix][java-case] document the other branch of the family. Its case-sensitive set includes `j`. The [working rule file][java-xml] has unconditional `oZ` and lacks a `km` token.
- **2011-10-30.** Mehdi Hasan Khan [added `rry` and `rrz`][rr-add], [corrected `rrz` to `rrZ`][rr-cap] and [updated the related r rules][rr]. Both `rry` and `rrZ` include a zero-width joiner (U+200D) in the output.
- **2011-10-31.** Rifat Nabi [changed the punctuation test][boundary] so nonletters, including digits, count as boundaries. The result for `2y` follows from that classifier. There is no separate ordinal substitution here. Mehdi Hasan Khan’s tests explicitly cover [`` oo` ``][oo] and [`` ee` ``][ee] as vowel signs.
- **2011-11-02 to 2011-11-05.** Rifat Nabi’s [Java JSON][java-json] and [working JavaScript parser][js-start] record the shared lineage. OmicronLab added `psh` → পশ to [Java][psh-java] and [JavaScript][psh-js] on November 5.
- **2012.** Rifat Nabi [changed the Unicode representation of `Y`, `R` and `Rh`][nukta] on January 13. Sarim Khan’s [first ibus-avro commit][ibus-start] used the JavaScript parser on February 3. The `bdh` → ব্ধ rule appears in [JavaScript on June 10][bdh-js], [ibus-avro on June 11][bdh-ibus] and [Java on June 17][bdh-java].
- **2014-02-09 to 2016-09-23.** Mehdi Hasan Khan [preserved a period before a digit on Windows][period]. On October 22, 2014, Rifat Nabi requested the same for [periods][period-issue] and [colons][colon-issue] in iAvro. Muhammad Mominul Huque authored [the 2016 implementation][numbers] and Rifat Nabi committed it. The condition checks the **next** key only, so `.5` also works. A lone period still gives । and a lone colon gives ঃ.
- **2021-03-07 to 2021-04-27.** Mehdi Hasan Khan [added a classic Go converter][go-start] and [documented the importance of muscle memory and whole-word tests][go]. Its 288 distinct rule records agree with [the JavaScript parser used by ibus-avro][ibus]. It omits both numeric exceptions. We found no indication that the omission was a deliberate reversal.
- **2025.** The later Windows converter edits, including the [license change][win-license], preserved the earlier typing rules. On May 26, Mehdi Hasan Khan [confirmed the team had agreed][colon-decision] to swap colon and visarga. The [tracking issue][colon-proposal] remains open, and neither the reviewed Windows code nor the later iAvro matcher implements the swap. For now a standalone `:` gives ঃ, and `` :` `` gives a literal colon. The June [Go README update][go-readme] discusses dictionary lookup.
- **2026-10-12.** In Rifat Nabi’s iAvro Swift migration, [the exact-match end bound][swift] accepts an exclusive index equal to the input length. The [previous matcher][objc] rejected it. That difference lets the `rr` rule see the final `r` in `rrr`. We follow the newer behavior. The source shows the effect, but the commit does not claim a specific `rrr` fix.

## Why `km` produces কম

This layout keeps ক and ম separate, following the Java, JavaScript and Go rules. That preserves `ekmatro` → একমাত্র. It also means that `rukmiNI` produces রুকমিণী and the layout cannot form ক্ম.

The [first public Windows revision](https://github.com/mugli/Avro-Keyboard/blob/fa4c0f8ab09aef932563ba2ca327eca37e105106/Keyboard%20and%20Spell%20checker/Classes/clsEnglishToBangla.pas#L568) already mapped `km` to ক্ম in 2010. The [2025 edits](https://github.com/mugli/Avro-Keyboard/blob/357e2bbb3dc93635b82e9d9b2d312bdd47757722/Keyboard%20and%20Spell%20checker/Classes/clsEnglishToBangla.pas#L657-L658) changed the formatting and capitalization of that line without changing its output.

The [first Go converter](https://github.com/mugli/libavrophonetic/blob/d7c70e1920b06dec12c945c5fde29c71040fecee/pkg/transliterate/staticcnv/patterns.go#L402-L420) already lacked a `km` rule in March 2021. Its history shows no removal and gives no reason for the omission.

## Parser comparison

| Keys | This layout | Windows parser with default JoNukta |
| --- | --- | --- |
| `km` | কম | ক্ম |
| `ekmatro` | একমাত্র | এক্মাত্র |
| `rukmiNI` | রুকমিণী | রুক্মিণী |
| `psh` | পশ | প্সহ |
| `rry` or `rrZ` | রর‍্য | র্‍্য |
| `` ee` `` | ী | ঈ |
| `` oo` `` | ু | উ |
| `Jh` | জহ | ঝ |
| `Jhinuk` | জহিনুক | ঝিনুক |
| `JNG` | জঞ | জ্ঞ |
| `koZ` | কঅ্য | ক্য |
| `2y` or `3y` | ২ইয় or ৩ইয় | ২য় or ৩য় |
| `rrr` | ররর | ররর |
| `3.14` | ৩.১৪ | ৩.১৪ |
| `12:30` | ১২:৩০ | ১২ঃ৩০ |

The [exact-output tests](../data/cases.tsv) also cover case sensitivity and ordinal endings with autocorrect disabled.

## Reading and verifying the rules

[The rule file](../data/rules.json) is UTF-8. We exported the Go rule records, kept a single copy of the identical `Sc` entries and folded the unreachable `AZ` and `` A` `` spellings into their lowercase equivalents. This leaves **286 reachable tokens**, 22 with context conditions. The only additions to the Go rule data are the two next-digit conditions. We also checked every normalized entry against [iAvro’s data][data]. The `rrr` decision concerns the matcher, so it needs no new token.

1. Lowercase ASCII letters except those in `case_sensitive`, then take the longest matching token. Pass through an unmatched key.
2. Evaluate the token’s `conditions` in order. Every test in a clause must pass. `prev` and `next` address the immediately adjacent folded input keys, independently of the Bangla output. A leading `!` negates a test. `punctuation` includes word boundaries and digits.
3. Use the first matching `emit` or the default value in `patterns`. Preserve exact Unicode sequences, including joiners. The generated m17n states track earlier keys and replay lookahead so that the next key is still processed. Returning to m17n’s initial state would commit the text. A separate boundary state lets Backspace undo a digit or an escape and restore its effect on preceding text.

### Backspace on long words

On m17n-lib 1.8.7 the built-in undo action replays the keys in the current composition. If processing a single event exceeds the library’s iteration limit, it resets the composition. One example is typing `bangla` ten times without spaces and pressing Backspace.

For long compositions the layout saves two positions at completed token boundaries. Each includes the input position, the position in the Bangla text and the phonetic state. Backspace replays only the ending from a safe position. Repeated deletion can reach the oldest usable position. In that case the layout commits any remaining text and passes Backspace to the application. The application then decides how to delete a character or a cluster.

### Verification

- The [local suite](../m17n/check.sh) verifies regeneration and exercises m17n with a fresh context per case. It includes [original Go examples][go-tests], disputed spellings and Backspace. The same 90 cases passed separately in private IBus 1.5.35 / ibus-m17n 1.4.42 and Fcitx 5.1.25 / fcitx5-m17n 5.1.9 sessions on Fedora with m17n-lib 1.8.7.
- In a separate audit the generated file matched all 414 literal input/output assertions extracted from [the Java test suite][java-tests]. Only the inputs and expected text were used.
- For every string of one to three ASCII letters and digits (242,234 inputs), we sent each string to m17n, pressed Space and stripped that terminating space. Exact results matched [Okkhor][okkhor] and [butter-fly04’s earlier m17n port][prior]. Both were comparison implementations. The rule data here came from the Go source. Go and [ibus-avro][ibus] differed from this layout on `rrr` alone in that set, producing র্র. The alphanumeric set cannot test punctuation.
- The [Windows converter][windows] differed on 7,924 of those inputs. We compiled the parser under Free Pascal in Delphi Unicode mode with stubs for Windows dependencies, autocorrect off and JoNukta at its default. This measures parser differences across synthetic strings. It tells us little about their frequency in everyday Bangla.
- We inspected iAvro’s rule data and matcher source. We did not run the macOS app, the Windows GUI or Ridmik. The cross-project comparisons above are review findings, separate from the small offline suite.

For future edits, add a dated source and a regression example first. Edit [data/rules.json](../data/rules.json), regenerate the file and run [the checks](development.md). Preserve the [upstream MIT notice][license] in the standalone file.

[go]: https://github.com/mugli/libavrophonetic/blob/1e2c2ae984b809a5df21c36997054425a35cd0da/rulebasedconv/rules_source.go#L1-L19
[discussion]: https://github.com/OpenBangla/OpenBangla-Keyboard/discussions/495
[win-start]: https://github.com/mugli/Avro-Keyboard/commit/fa4c0f8ab09aef932563ba2ca327eca37e105106
[jo]: https://github.com/mugli/Avro-Keyboard/commit/ce23619506a2ed9df88ff7df01038224d62852d3
[win-update]: https://github.com/mugli/Avro-Keyboard/commit/20304c5bd6d812a1a8436c0f36612b21f9d13a27
[jo-default]: https://github.com/mugli/Avro-Keyboard/blob/6766d27fd2c7b41d0ce77fe872f90d2f6348c3b1/Keyboard%20and%20Spell%20checker/Units/uRegistrySettings.pas#L328
[java-config]: https://github.com/torifat/JAvroPhonetic/commit/9404bdc1b20a733e46553228825e3b3c134527a7
[java-case]: https://github.com/torifat/JAvroPhonetic/commit/d2cd9dabf84a5c656059a132636c76815996c3eb
[java-xml]: https://github.com/torifat/JAvroPhonetic/blob/773b02bd75468d0e43b2cf973119fb90ce76468b/src/com/omicronlab/avro/phonetic/phonetic.xml
[rr-add]: https://github.com/torifat/JAvroPhonetic/commit/f250acfcdf14477e58a506927df6d82f08f108fc
[rr-cap]: https://github.com/torifat/JAvroPhonetic/commit/750c4bbbca060b304042ea4ea1142915bf4a7b7d
[rr]: https://github.com/torifat/JAvroPhonetic/commit/9a241300781c7b05962bd435b3db1aeab5757c5f
[boundary]: https://github.com/torifat/JAvroPhonetic/commit/a5f24723268493fa5fbc09e24a6412ab7d08bc28
[oo]: https://github.com/torifat/JAvroPhonetic/blob/773b02bd75468d0e43b2cf973119fb90ce76468b/test/com/omicronlab/avro/AvroTest.java#L358
[ee]: https://github.com/torifat/JAvroPhonetic/blob/773b02bd75468d0e43b2cf973119fb90ce76468b/test/com/omicronlab/avro/AvroTest.java#L433
[java-json]: https://github.com/torifat/JAvroPhonetic/commit/19c4732810b0ad7e09fb843f6b9324509b4201c3
[js-start]: https://github.com/torifat/jsAvroPhonetic/commit/ca7e77a426601b3c08d3a30f67129cfd2e5c6a65
[psh-java]: https://github.com/torifat/JAvroPhonetic/commit/54f86801489de7f6da82d19b1141ac7c070d637d
[psh-js]: https://github.com/torifat/jsAvroPhonetic/commit/48c4905e51780ddfc907378c6ff64611d7521d60
[nukta]: https://github.com/torifat/jsAvroPhonetic/commit/ea2f17af28df609e719cd486557007fb099e9b09
[ibus-start]: https://github.com/sarim/ibus-avro/commit/95b0433564c1d32b97dac7271e64fcd9a472774c
[bdh-js]: https://github.com/torifat/jsAvroPhonetic/commit/6caba689d42e007f60d38493344a10966f1a2572
[bdh-ibus]: https://github.com/sarim/ibus-avro/commit/02bc0e8079f3c0b933419cfdc293ab128aaeceaa
[bdh-java]: https://github.com/torifat/JAvroPhonetic/commit/dcab286a157d26e7ecb6c0d60c2ccfc5deda9320
[period]: https://github.com/mugli/Avro-Keyboard/commit/5ce1948a83445ae191ec48c0fa75d86549e2aa8b
[period-issue]: https://github.com/torifat/iAvro/issues/13
[colon-issue]: https://github.com/torifat/iAvro/issues/14
[numbers]: https://github.com/torifat/iAvro/commit/052e51b20c38ba7714286278f6fb861f3a0f77c3
[go-start]: https://github.com/mugli/libavrophonetic/commit/d7c70e1920b06dec12c945c5fde29c71040fecee
[ibus]: https://github.com/sarim/ibus-avro/blob/dd521a139af0b4bb64eaeeca44fef03f5fb770cf/avrolib.js
[win-license]: https://github.com/mugli/Avro-Keyboard/commit/357e2bbb3dc93635b82e9d9b2d312bdd47757722
[colon-decision]: https://github.com/mugli/Avro-Keyboard/issues/82#issuecomment-2910199597
[colon-proposal]: https://github.com/mugli/Avro-Keyboard/issues/88
[go-readme]: https://github.com/mugli/libavrophonetic/commit/e068cc0ae6c691147e8322b53ae967cae154ac86
[swift]: https://github.com/torifat/iAvro/blob/645c505301e2cf8e761cf9c408c251b08a506235/Sources/Parsers/PatternMatcher.swift#L139-L155
[objc]: https://github.com/torifat/iAvro/blob/8c18bc9e4307be8c7c62ca014c10a75363edb548/AvroParser.m#L285-L291
[data]: https://github.com/torifat/iAvro/blob/645c505301e2cf8e761cf9c408c251b08a506235/data.json
[go-tests]: https://github.com/mugli/libavrophonetic/blob/1e2c2ae984b809a5df21c36997054425a35cd0da/rulebasedconv/testdata.txt
[java-tests]: https://github.com/torifat/JAvroPhonetic/blob/f1dcd12752879d88308ed5d8ff0b4d28cd3d4e64/src/test/java/com/omicronlab/avro/AvroTest.java
[okkhor]: https://github.com/gulshan/okkhor/tree/090b24cb078394c93ced720f26f911c0c2cd63e6
[prior]: https://github.com/butter-fly04/avro-m17n/tree/3eddd1ebb937a110a89e3bc39d1b8b25d647b419
[windows]: https://github.com/mugli/Avro-Keyboard/blob/6766d27fd2c7b41d0ce77fe872f90d2f6348c3b1/Keyboard%20and%20Spell%20checker/Classes/clsEnglishToBangla.pas
[license]: https://github.com/mugli/libavrophonetic/blob/1e2c2ae984b809a5df21c36997054425a35cd0da/LICENSE
