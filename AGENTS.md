# Avro Phonetic

- Keep both implementations rule-based and the JavaScript library dependency-free. Leave out dictionaries, suggestions and autocorrect.
- Write documentation in English. Use Bengali only where needed to show exact text. Keep guides in `docs/` and omit typing tips.
- For rule changes, record the source and date in `docs/history.md` and add a regression case to `data/cases.tsv`. Keep Backspace cases in `m17n/backspace.tsv`.
- Edit `data/rules.json` or `m17n/generate.py`, then run `python3 m17n/generate.py` and `m17n/check.sh`. Run `npm test` for rule or JavaScript changes. Include the regenerated `.mim` file with the change.

## Commits

- Keep each commit focused on one logical change.
- Split unrelated changes into separate commits.
- Limit the subject line to 50 characters.
- Omit type prefixes such as `feat:`, `fix:`, and `chore:`.
