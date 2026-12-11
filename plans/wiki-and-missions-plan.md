# Plan: Deadzone optional missions, wiki search, wiki entity pages

Plan only. Nothing in the app has changed yet.

## What the PDF holds (13 pages)

- **Lore (pages 5, 48-90):** "The World of Deadzone" intro, plus one page of background each for the Plague, Enforcers, Veer-Myn, Forge Fathers, Asterians, Marauders, Rebs and Mercs.
- **Missions (pages 40-43):** these come from an **older edition** of Deadzone (it uses an 8-sided dice roll, 12 VP target and four core missions). The portal's rules reader already holds the 3rd edition Scenarios chapter (20 scenarios, including its own Patrol, Scour and Breakthrough). The PDF has:
  - Mission selection table (1-2 Patrol, 3-4 Scour, 5-6 Breakthrough, 7-8 Search & Destroy)
  - Scour, Breakthrough (older versions, different from the 3rd edition ones already in the app)
  - **Search and Destroy** (not in the app yet), with an objective map (2 VP centre, 1 VP either side)
  - **Larger Games** table (points vs mission; the table looks garbled in the source, it lists "Scour" twice instead of VP targets)
  - **New Recon Effects** table (d8 results)
  - **Secret Missions** tables for Patrol, Scour, Breakthrough, Search & Destroy, plus "Keeping missions secret" tips
  - Note: Secret Missions: Breakthrough lists "3-4" then "4-6" in the source (a typo; probably 5-6).
- Deployment maps are pictures in the PDF, so they need to be cropped from the page renders, like the existing scenario maps in `src/maps/`.

## Phase 1: Optional missions in Deadzone rules (small, Sonnet)

- Add a new chapter after Scenarios in `src/deadzone_rules.json`: **"Optional Missions (classic)"**, with sections: Selecting a mission, Search and Destroy, Classic Scour, Classic Breakthrough, Larger Games, New Recon Effects, Secret Missions (one section per mission), Keeping missions secret.
- Each section gets an "Optional" badge in the rules reader (a flag on the section, e.g. `"o": 1`, rendered as a small tag next to the title), and the chapter intro says these are classic-edition missions, not 3rd edition.
- Crop the Search and Destroy, Scour and Breakthrough maps into `src/maps/` and show them like the existing scenario maps.
- Mission text written close to the printed wording (rules need to be exact), lore blurbs summarised.
- Version bump, design.md update, test desktop and 390px, push.

## Phase 2: Whole-wiki search (small, Sonnet)

- The rules reader already has full-text search with chapter, snippet and highlight. Reuse the same approach in `src/wiki.tpl.html`.
- Build a search index at load: every article split into sections (by `##`/`###` heading), lower-cased, markdown stripped.
- Typing in the search box shows a results list in the main pane: article title, section heading, a ~160 character snippet with the match highlighted, ranked by title match first, then heading match, then number of hits. Tapping a result opens the article, scrolls to that section, and highlights the term.
- Searches unit names, weapon names and keywords on faction pages too, once Phase 4/5 pages exist.
- Size is fine: the wiki text is about 210 KB, so no server or prebuilt index is needed.

## Phase 3: Fold the PDF lore into faction articles (small, Sonnet)

- Veer-Myn article is nearly empty (112 characters): write a proper summary from the PDF.
- Other factions already have long Fandom text. Add only facts that are new (e.g. Plague first found in the Death Arc in the Fifth Sphere; Enforcers made by a Council nanite programme; Marauders replaced after the Mandrake Rebellion).
- Add a short "The World of Deadzone" lore article (GCPS, Corporations, Council of Seven, Containment Protocol, why Deadzones exist) or fold it into the existing Containment Protocol article.
- Summarised in my own words, not copied. Credit line in plain text: "Background summarised from the Deadzone rulebook (Mantic Games)" alongside the existing CC BY-SA credit.
- A Mercs article is new (no Mercs faction page exists now).

## Phase 4: Find the entities and get your sign-off (medium, Opus)

- A script pulls candidate names from: the wiki text (Fandom lore), the PDF lore, and the unit and weapon data in the app.
- Rough counts from a first pass:
  - About 310 capitalised names repeat in the lore text. After removing junk ("However", "They") and duplicates (Asterian/Asterians), my guess is **120 to 200 real entities**: people (e.g. Gora, Nem-rath), places and star systems (Neo Matsudo, Star Realm, Death Arc, Exham, Pluton), species (Orcs, Gorans, Teratons, Yndij), events (Mandrake Rebellion, Containment Protocol, Death Arc incidents), organisations (House Kajima, Clade Burning Tide).
  - Weapons: **about 320 named weapons in Deadzone data and 190 in Epic Warpath**. Many are generic ("Blades", "Body Slam", "Carbine").
  - Vehicles: **68 Epic Warpath vehicle units**, plus walkers and super-heavies (32 more), plus a few Deadzone vehicles.
- Automatic extraction will make mistakes: it will miss names in lower case, merge different people with the same name, and wrongly sort places vs ships vs organisations. So the output is a review list (`src/wiki_entities.json` plus a readable table for you) with name, type, aliases, source articles and a one-line summary. **You tick, fix or reject entries before any pages are written.** Opus is worth it here because it is mostly judgement about what is a real entity and what type it is.

## Phase 5: Entity pages and links (large, split into 2-3 pushes, Sonnet)

- Each approved entity becomes an article with a new `kind` (person, place, species, event, weapon, vehicle, organisation). The left menu and home page get those groups.
- Lore entities (people, places, species, events): 1-4 paragraph summaries written from the existing lore text, with a "Mentioned in" list linking back to every article that names it.
- Auto-linking: at build time, the first mention of an entity's name or alias in each article becomes a link to its page. Longest name wins, so "Council of Seven" links before "Council".
- Weapons and vehicles: built from the army data, showing stats per game and which units carry them. **These will be thin**: the data has stats but almost no descriptive lore, so most weapon pages will just be a stat table plus a list of units. I recommend one page per **named or branded** weapon (e.g. "Accutek Shotgun", "Noh Pistol", "Astral Lance") and a single "Weapons index" table for generic ones like "Blades", instead of 500 near-empty pages.
- No links to outside sites. CC BY-SA credit and rulebook credit at the foot of every page.

## Suggested order

| Phase | Size | Model |
|---|---|---|
| 1. Optional missions | Small, 1 push | Sonnet |
| 2. Whole-wiki search | Small, 1 push | Sonnet |
| 3. PDF lore into factions | Small, 1 push | Sonnet |
| 4. Entity list for review | Medium, no app change, ends with your review | Opus |
| 5. Entity pages + links | Large, 2-3 pushes | Sonnet (Opus if summaries come out poor) |

Phases 1, 2 and 3 are independent and quick. Phase 5 needs your review from Phase 4 first.

## Questions for you

1. Missions: the PDF ones are older-edition rules. Show them as an "Optional (classic)" chapter next to the 3rd edition scenarios, or only add the parts that are new (Search & Destroy, Secret Missions, Recon Effects, Larger Games) and skip the classic Scour/Breakthrough?
2. Should mission text be kept as printed (rules wording), or summarised like the rest of the rules reader?
3. Weapons: one page per named weapon plus an index for generic ones, or literally a page for every weapon name?
4. The Larger Games table looks wrong in the source. Do you know the intended VP targets for 150/200 points?
