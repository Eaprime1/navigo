# navigo

The home of navigo names: who each navigo is, how names are formed, and where each name was seen.

A **navigo** is a working pair: Eric and one AI model, sometimes on one platform. This repo keeps the names
readable across platforms, models and repos, so nobody has to write them out from memory.

`custody: 202612120324 · suit: ♣️ Club (working copy) · plank: 1/3`

## The pattern (settled 2026-11-28)

| Form | Meaning | Example |
| --- | --- | --- |
| `navigo_<model>` | Eric and a model working together | `navigo_gemini` |
| `navigo_<platform>-<model>` | that pair working on one platform | `navigo_gdrive-claude` |

Role first, model last, all lower case. Platforms use short forms: `gcp` for Google Cloud, `gdrive` for
Google Drive. Full rules: [docs/naming-pattern.md](docs/naming-pattern.md).

## Settled names

| Name | Who | Where |
| --- | --- | --- |
| `navigo_gemini` | Eric and Gemini | any |
| `navigo_gcp-gemini` | Eric and Gemini | Google Cloud |
| `navigo_gdrive-gemini` | Eric and Gemini | Google Drive |
| `navigo_gdrive-claude` | Eric and Claude | Google Drive |

Every other name in this repo is **proposed, unconfirmed, lore or an idea** until Eric settles it.

## What lives here

| Path | What it holds |
| --- | --- |
| [registry/navigo-names.yaml](registry/navigo-names.yaml) | every name, its scheme, status and source (machine-readable) |
| [docs/naming-pattern.md](docs/naming-pattern.md) | the pattern and how a name is settled |
| [docs/schemes.md](docs/schemes.md) | the other naming schemes found (numbers, keys, labels, aliases) and where they clash |
| [docs/ideas.md](docs/ideas.md) | Claude's suggested names, unconfirmed |
| [tools/check_names.py](tools/check_names.py) | checks the registry; runs on every PR that touches it |
| [.navigo/](.navigo/) | working notes, including the navigo0/1/2 numbering note, and carbonites |
| [CUSTODY.md](CUSTODY.md) | custody log for this repo |

## Adding or settling a name

1. Add the row to `registry/navigo-names.yaml` with `status: proposed` (or `idea`) and its source.
2. Run `python3 tools/check_names.py` (needs `pyyaml`).
3. Open a PR. Eric settles a name by changing its status to `settled`.
4. Nothing is deleted: retire a row with `status: retired`.

The conversation copy of the list is the "Navigo names" doc in the navigo-names channel. When a name settles
in one place, update the other.

## Open work in this repo

- PR #1: harmonic voice aliases (N·α … N·ε), draft, waiting on Eric.
- PR #2: Voices of Navigo attribution manifesto, waiting on Eric.

*enjoy the journey*
