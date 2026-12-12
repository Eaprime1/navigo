# Naming pattern

`custody: 202612120324 · status: settled pattern, extensions proposed`

## Settled (Eric, 2026-11-28)

- `navigo_<model>`: Eric and a model working together. Example: `navigo_gemini`.
- `navigo_<platform>-<model>`: that pair working on one platform. Example: `navigo_gcp-gemini`.
- Role first (`navigo`), model last, all lower case.
- Platforms use short forms. Settled: `gcp` (Google Cloud), `gdrive` (Google Drive).

The platform goes first in the second part because one platform can host many models: Google Cloud is not
Gemini's alone, so `navigo_gcp-gemini` leaves room for `navigo_gcp-claude`.

## Shape check

`tools/check_names.py` checks pattern names against:

```
^navigo_[a-z0-9]+(-[a-z0-9]+)?$
```

The check only tests the shape. It can't tell a platform from a space or a model, so a name like
`navigo_maw-claude` passes the shape and still breaks the rule (maw is a project, not a platform). The
registry's `fits_pattern` field records that judgement by hand.

## Status of a name

| Status | Meaning |
| --- | --- |
| settled | Eric confirmed it |
| proposed | written down as a proposal somewhere, not confirmed |
| unconfirmed | seen in the record; meaning or owner unclear |
| idea | Claude's suggestion only |
| lore | a story or archive name, kept for reference |
| shadow | unlisted or not yet found, on purpose |
| retired | no longer used; the row stays |

## Proposed extensions (not settled)

These are Claude's ideas, listed so they can be judged. See [ideas.md](ideas.md).

- `.space` for a channel, project or repo: `navigo_duet-claude.maw`.
- `@device` for a machine: `navigo_code-claude@mulberrytree`.
- `.tNN` for a thread inside a space: `navigo_duet-claude.t01` (custos podiums.md currently uses `-t01`).

*enjoy the journey*
