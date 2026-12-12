# Copilot instructions for Eaprime1/navigo

This repo holds navigo names: Eric paired with an AI model, sometimes on a platform. It is documentation and
one YAML registry. There is no application code beyond `tools/check_names.py`.

## Rules

- **Pattern:** `navigo_<model>` or `navigo_<platform>-<model>`, all lower case, role first, model last.
  Short platform names: `gcp`, `gdrive`.
- **Never mark a name `settled`.** Only Eric settles names. New rows are `proposed` or `idea`.
- **Never delete a row or a file.** Retire a row with `status: retired`. Keep old copies under
  `.navigo/carbonites/` with a `YYYYMMDDHHMM_` prefix.
- **Every row has a source:** where the name was seen, in a few words.
- **Public repo:** no keys, tokens, email addresses, street addresses, location data or conversation ids.
- **Custody stamps** use `YYYYMMDDHHMM` (Pacific time). Add a line to `CUSTODY.md` for each PR.
- Keep the README's settled table, `registry/navigo-names.yaml` and the "Navigo names" doc in step.

## Checks

Run `python3 tools/check_names.py` before opening a PR. The `check-names` workflow runs it on PRs that touch
`registry/` or the script.

## PRs

- Open PRs as drafts. Eric merges.
- Describe the change with a "Before:" and an "After:" paragraph.
- In PR comments, describe a seal or merge cue in words; Eric posts the cue.
- End PR text with "enjoy the journey".
