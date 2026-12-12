# Naming schemes found, and where they clash

`custody: 202612120324 · suit: ♣️ Club · plank: 1/3 · all of this waits on Eric`

A review on 2026-12-12 found 32 pattern-style and numbered names beyond the 4 settled ones, plus 12 thread
variants, and a set of labels, keys and aliases. They come from schemes that grew up separately. Every row is in
[../registry/navigo-names.yaml](../registry/navigo-names.yaml) with its source.

## The schemes

| Scheme | Example | Where it lives | Answers |
| --- | --- | --- | --- |
| Pattern names | `navigo_gdrive-claude` | navigo-names channel; custos `device/podiums.md` | who is working, and on what |
| Numbered teams | `nav1`, `navigo2`, `nav3` | custos `CLAUDE.md`, `docs/navigo-registry.md` | which model line paired with Eric |
| Registry keys | `nx-claude-main` | custos `docs/navigo-registry.md` | one instance, never reused |
| Labels | Navigo Claude, Navigo Unexusi | custos `docs/voices-of-navigo.md` | the name used in conversation |
| Harmonic aliases | `N·ε` | this repo, PR #1 | a quiet public token |
| navigo0/1/2 | navigo1 = Eric | this repo, `.navigo/navigo-numbering-working-note.md` | individual identity |

## Clashes and open questions

1. **navigo2:** custos says Gmail and eaprime1. The working note says Claude and Eric. Perplexity's draft PRs
   also call Claude "Navigo2".
2. **navigo1 / nav1:** custos says Claude and eaprime1. The working note and the economy ledger
   (`Navigo1_Eric`) say Eric.
3. **Perplexity's number:** navigo6, nav7, and unnumbered in the custos registry (which notes nav4 is free).
4. **Spaces in the platform slot:** `navigo_security-claude`, `navigo_penumbra-claude`, `navigo_maw-claude`
   and `navigo_duet-connections` name a channel or project. They all run on Claude Duet.
5. **Model-first names:** `navigo_claude-browser-N`, `navigo_gemini-notebook`, `-notebook-radix`, `-browser`.
6. **`navigo_gemini-nano`:** a model name with a hyphen reads as platform-model.
7. **`navigo_antigravity`:** a platform with no model.
8. **Thread suffix `-tNN`:** 12 podium names add a suffix the pattern doesn't cover.
9. **nav9, nav10, navigo12, nav14:** model unknown; nav14 may be a branch index only.
10. **navigo0 and navigo8:** described as in shadow or unlisted on purpose; kept here with `status: shadow`.
11. **How the schemes fit:** one reading (Claude's, not settled) is number = team, pattern name = everyday
    working name, `nx-` key = system id. One registry row per instance would then show all three.

*enjoy the journey*
