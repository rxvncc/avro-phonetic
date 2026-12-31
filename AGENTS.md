# Avro Phonetic

- Keep the layout self-contained and rule-based. Leave out dictionaries, suggestions and autocorrect.
- Write documentation in English. Use Bengali only where needed to show exact text. Keep guides in `docs/` and omit typing tips.
- For rule changes, record the source and date in `docs/history.md` and add a regression case to `tests/cases.tsv`.
- Edit `rules.json` or `tools/generate.py`, then run `python3 tools/generate.py` and `tests/check`. Include the regenerated `.mim` file with the change.

## Commits

- Keep each commit focused on one logical change.
- Split unrelated changes into separate commits.
- Limit the subject line to 50 characters.
- Omit type prefixes such as `feat:`, `fix:`, and `chore:`.
