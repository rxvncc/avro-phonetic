# Transliteration

Read each input as a complete sequence of keystrokes.
Case matters for `o i u d g j n r s t y z`. For example, `kSh` gives ক্ষ and `ksh` gives কশ.

[Vowels](#vowels) · [Consonants and signs](#consonants-and-signs) · [Conjuncts](conjuncts.md) · [Unsupported conjuncts](conjuncts.md#unsupported-conjuncts) · [Digits](#digits) · [Punctuation](#punctuation)

## Vowels

The same keys can produce a letter on its own or a vowel sign after a consonant.
The dotted circle marks where the consonant goes. The inherent vowel অ has no sign.

| Vowel | Input | Sign | After ক | Output |
| --- | --- | --- | --- | --- |
| অ | `o` | — | `ko` | ক |
| আ | `a` | ◌া | `ka` | কা |
| ই | `i` | ◌ি | `ki` | কি |
| ঈ | `I`, `ee` | ◌ী | `kI`, `kee` | কী |
| উ | `u`, `oo` | ◌ু | `ku`, `koo` | কু |
| ঊ | `U` | ◌ূ | `kU` | কূ |
| ঋ | `rri` | ◌ৃ | `krri` | কৃ |
| এ | `e` | ◌ে | `ke` | কে |
| ঐ | `OI` | ◌ৈ | `kOI` | কৈ |
| ও | `O` | ◌ো | `kO` | কো |
| ঔ | `OU` | ◌ৌ | `kOU` | কৌ |

### Vowels in context

After a vowel, `a` can add য়া and `o` can produce ও. A longer match such as
`oo` takes precedence over two separate keys.

| Input | Output |
| --- | --- |
| `ia` | ইয়া |
| `aa` | আআ |
| `ao` | আও |
| `oo` | উ |
| `aZ` | অ্যা |
| `oZ` | অ্য |
| `koZ` | কঅ্য |
| `hrri` | হৃ |

### Explicit vowel signs

A trailing backtick selects the sign directly. The dotted circle is a placeholder.
The sequence <code>o&#96;</code> produces no character.

| Sign | Input |
| --- | --- |
| ◌া | <code>a&#96;</code> |
| ◌ি | <code>i&#96;</code> |
| ◌ী | <code>I&#96;</code> |
| ◌ী | <code>ee&#96;</code> |
| ◌ু | <code>u&#96;</code> |
| ◌ু | <code>oo&#96;</code> |
| ◌ূ | <code>U&#96;</code> |
| ◌ৃ | <code>rri&#96;</code> |
| ◌ে | <code>e&#96;</code> |
| ◌ৈ | <code>OI&#96;</code> |
| ◌ো | <code>O&#96;</code> |
| ◌ৌ | <code>OU&#96;</code> |

## Consonants and signs

| Output | Input |
| --- | --- |
| ক | `k`, `q` |
| খ | `kh` |
| গ | `g`, `G` |
| ঘ | `gh`, `Gh` |
| ঙ | `Ng` |
| চ | `c` |
| ছ | `ch` |
| জ | `j`, `J` |
| ঝ | `jh` |
| ঞ | `NG` |
| ট | `T` |
| ঠ | `Th` |
| ড | `D` |
| ঢ | `Dh` |
| ণ | `N` |
| ত | `t` |
| থ | `th` |
| দ | `d` |
| ধ | `dh` |
| ন | `n` |
| প | `p` |
| ফ | `f`, `ph` |
| ব | `b` |
| ভ | `bh`, `v` |
| ম | `m` |
| য | `z` |
| র | `r` |
| ল | `l` |
| শ | `S`, `sh` |
| ষ | `Sh` |
| স | `s` |
| হ | `h` |
| ড় | `R` |
| ঢ় | `Rh` |
| য় | `Y` |
| ৎ | <code>t&#96;&#96;</code> |
| ং | `ng` |
| ঃ | `:` |
| ঁ | `^` |

### Reph and phala

A leading `rr` before a consonant can form reph (রেফ). After a consonant,
`r`, `w`, and `y` or `Z` can form র-ফলা, ব-ফলা and য-ফলা respectively.
On its own, `Z` produces ◌্য. The dotted circle marks the missing base.
The distinction between `rrz` (র্য) and `ry` (র‍্য) is a zero-width joiner
(U+200D) after র in the second form. The same joiner appears in `rZ`.

| Input | Output |
| --- | --- |
| `rrk` | র্ক |
| `rrz` | র্য |
| `kr` | ক্র |
| `kw` | ক্ব |
| `ky` | ক্য |
| `kZ` | ক্য |
| `kry` | ক্র্য |
| `krZ` | ক্র্য |
| `rr` | রর |
| `krr` | ক্রর |
| `ry` | র‍্য |
| `rZ` | র‍্য |
| `rry` | রর‍্য |
| `rrZ` | রর‍্য |

### Other contextual forms

At the start of a sequence, `y`, `w` and `x` behave differently from their
forms after a letter. A digit also acts as a boundary for `y`.
Both `kx` and `kkh` produce ক্ষ. Adding `r` gives ক্ষর and ক্ষ্র respectively.

| Input | Output |
| --- | --- |
| `y` | ইয় |
| `ay` | আয় |
| `2y` | ২ইয় |
| `2Y` | ২য় |
| `w` | ও |
| `wa` | ওয়া |
| `aw` | আও |
| `x` | এক্স |
| `ax` | আক্স |
| `kxr` | ক্ষর |
| `kkhr` | ক্ষ্র |

### The ng sequence

`ng` alone gives ং. A following vowel can change the entire sequence to a form of ঙ্গ.

| Input | Output |
| --- | --- |
| `ng` | ং |
| `ngo` | ঙ্গ |
| `nga` | ঙ্গা |
| `ngi` | ঙ্গি |
| `ngI` | ঙ্গী |
| `ngu` | ঙ্গু |
| `ngU` | ঙ্গূ |
| `nge` | ঙ্গে |
| `ngOI` | ঙ্গৈ |
| `ngO` | ঙ্গো |
| `ngOU` | ঙ্গৌ |

### Sequences with separate letters

These inputs have dedicated spellings in the rules. The first two letters
stay separate even where a shorter match would join them.

| Input | Output |
| --- | --- |
| `Ngr` | ঙর |
| `NGr` | ঞর |
| `ngr` | ংর |
| `ksh` | কশ |
| `lgh` | লঘ |
| `lkh` | লখ |
| `lph` | লফ |
| `mpl` | মপ্ল |
| `nsh` | নশ |
| `psh` | পশ |

## Digits

| Input | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Output | ০ | ১ | ২ | ৩ | ৪ | ৫ | ৬ | ৭ | ৮ | ৯ |

## Punctuation

A period or colon immediately before a digit stays literal. Two periods produce
two danda characters. Three periods stay literal.

| Input | Output |
| --- | --- |
| `.` | । |
| `..` | ।। |
| `...` | ... |
| <code>.&#96;</code> | . |
| `:` | ঃ |
| <code>:&#96;</code> | : |
| <code>^&#96;</code> | ^ |
| `,` | , |
| `$` | ৳ |
| `.5` | .৫ |
| `12:30` | ১২:৩০ |

### Separators and hasanta

A backtick (<code>&#96;</code>) on its own emits nothing. Between letters it can interrupt a match.
Two commas (`,,`) insert a hasanta (U+09CD) followed by a zero-width non-joiner
(U+200C), which keeps the following consonant separate.

| Input | Output |
| --- | --- |
| `amra` | আম্রা |
| <code>am&#96;ra</code> | আমরা |
| `km` | কম |
| `k,,m` | ক্‌ম |

[Conjuncts](conjuncts.md) · [Rule history](history.md) · [README](../README.md)
