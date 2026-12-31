# Build and test the layout

The [generator](../m17n/generate.py) converts the [phonetic rules](../data/rules.json) into the [m17n layout](../m17n/bn-avro-phonetic.mim). If you only want to use the layout, follow the [installation guide](install.md).

Run the commands below from the repository root.

## Change a rule

1. Record the source and date of the change in the [rule history](history.md).
2. Add a case to [data/cases.tsv](../data/cases.tsv). Put Backspace sequences in [m17n/backspace.tsv](../m17n/backspace.tsv). Separate the keystrokes and expected output with a single tab.
3. Edit `data/rules.json` and regenerate the layout with Python 3.9 or later.

```sh
python3 m17n/generate.py
```

Commit the generated file alongside the updated rules and tests so users can download the layout directly.

## Update the references

The [reference generator](../tools/reference.py) builds the [transliteration chart](transliteration.md) and [conjunct list](conjuncts.md) from the rules and selected examples. Edit the prose and combined spellings in the generator. Regenerate both pages and include them with the change.

```sh
python3 tools/reference.py
```

Every pattern needs an example. The test suite checks both pages for stale content and replays their inputs against the layout.

## Verify the generated file

This command checks that the layout matches the rules without rewriting the file.

```sh
python3 m17n/generate.py --check
```

## Run the tests

On Fedora, install the test dependencies.

```sh
sudo dnf install gcc pkgconf-pkg-config m17n-lib-devel m17n-db
```

Then run the [test suite](../m17n/check.sh).

```sh
m17n/check.sh
```

The suite verifies the generated file, then runs a [C program](../m17n/keys.c) that sends each test sequence to m17n and checks the exact output. It uses a temporary home directory and leaves your desktop settings unchanged.

[Back to the README](../README.md)
