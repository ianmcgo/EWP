
## Deadzone scenario maps

- Each scenario section in src/deadzone_rules.json carries an "img" key naming a file in src/maps/ (s01.jpg to s20.jpg, volcano.jpg, crossroads.jpg, sliding.jpg, multiplayer.jpg, multimat.jpg).
- src/build.py embeds each map as a base64 JPEG data URI and prepends it to the section body as a figure.dzmap, so index.html stays a single file.
- Maps are cropped from the rulebook photos. The s01 to s20 maps were straightened using an automatic tilt estimate and checked by eye; crop boxes are not recorded in the repo.

## Deadzone optional missions

- Chapter "Optional Missions (classic)" sits right after Scenarios in src/deadzone_rules.json. Source: Ian's upload Deadzone-Rulebook-15-06-edited-edited.pdf, pages 40-43 of an older Deadzone edition (d8 mission roll, 12 VP target). Page refs (p.40-43) are that book's pages, not the 3rd edition book.
- Content: About, Selecting a mission, Search and Destroy, Classic Scour, Classic Breakthrough, Alternative missions, Larger Games, New Recon Effects, Secret Missions plus one table per mission (level 2), Keeping missions secret. Rules text follows the printed wording; flavour is lightly trimmed.
- Sections carry "o": 1. secHead() shows an OPTIONAL badge (.o-badge) for them. Two source errors were resolved by Ian's request ("use logic") and marked in a p.srcnote "Corrected" box:
  - Larger Games: the printed table lists mission names instead of VP targets; replaced with 12 VP per 100 points (150=18, 200=24, 250=30, 300=36). Reason: keeps the stated 12 VP at 100 points ratio. A guess, not from the book.
  - Secret Missions: Breakthrough: Assassinate printed 4-6, shown as 5-6. Reason: every other d8 table uses 1-2, 3-4, 5-6, 7-8.
- Maps c01-search-destroy.jpg, c02-scour.jpg, c03-breakthrough.jpg in src/maps/ were cropped from 200 dpi page renders, trimmed to the red and blue deployment bars.
- The Deadzone scenario panel has a second link, "Optional classic missions", that opens this chapter by title (data-openrules is matched against the lower-cased chapter title).

## Deadzone pre-constructed teams

- src/dz_teams.json holds the printed 200-point Deadzone lists (eight unique teams). build.py injects it as DZ_TEAMS.
- GAMES.dz has teams: true. render() then calls renderTeams(), which shows the team selector and a read-only team sheet, with the Epic Warpath builder chrome hidden through the nogame class.
- Team points and VP are computed from the unit data and match the printed totals.
- Custom Deadzone list building needs the full Deadzone unit catalogue, which is not in the app yet.

## Deadzone faction and list framework

- src/dz_teams.json holds factions (id, name) and the pre-constructed teams. A team can carry a "faction" id; teams without one appear only on Home and under Pre-constructed teams.
- Navigation is dzNav {screen: home | faction | team | list}. Faction buttons open a faction page with New list, its saved lists and its teams.
- Lists are stored in localStorage under ewp_dz_lists_v1 as {id, name, faction, source, units, updated}. source is the team index a list was copied from, or null.
- A new list starts empty. Unit data for Deadzone is not in the app, so units come only from copying a pre-constructed team. Adding units needs the Deadzone catalogue.
- Points are summed from unit pts against a 200-point limit, and the list turns red when over.

## Deadzone unit catalogue (Asterians)

- src/dz_teams.json has a "catalogue" object keyed by faction id. Asterians has 42 entries from the printed Asterians list (918 points, 89 VP).
- Each entry is one unit with one weapon option, so a model with several weapon options has one entry per option (for example MARIONETTE (Sniper Rifle) and MARIONETTE (Phlogistor)). Entries that share one printed datasheet use its shared stat line.
- A list page shows "Add units" for its faction. Adding copies the entry into the list, so a list unit can later differ from the catalogue without affecting it.
- The printed builder uses a 150-point list limit. Lists use the 200-point limit of the pre-constructed teams.

## Deadzone unit pictures (local files)

- `images/units/` holds single-model photos Ian supplied in Deadzone-Unit-Images.zip (Dec 2026, 112 photos, mostly Firefight unit shots). Each was trimmed of white border, flattened onto white and saved as WebP (quality 88); file names are the zip name slugged (lower case, hyphens).
- `src/dz_images.json` values may be `https://` URLs or repo-relative paths starting `images/`. build.py attaches both. Relative paths only work when `index.html` sits at the repo root next to `images/` (GitHub Pages).
- Matching is by catalogue base name (text before " ("), so one photo covers every loadout of that unit. A supplied single-model photo replaces any store or pack photo for the same unit (47 replaced, 45 added in v1.1).
- Warmonger Blaine uses `blaine.webp` in all 12 factions. Loose matches: Boomer = "Boomer, Grenadier", Commando Skyscraper = "Sky Scraper", Heavy Inferno Drill = "Inferno Drill", Malignus = "Malignus Chem Thrower" (all Malignus loadouts), Stage 3a 'ghoul' = "Stage 3A", Stage 1a 'plaguelord' = "Stage 1A", Enforcer Strider = Enforcers "Strider", Aberration covers both The Plague Aberration and Mazon Labs Aberration Specimen.
- Not used yet (no matching Deadzone unit, or the match was unclear): Aqissiaq, Blaine on Jetbike, Brokkr Bike/Engineer/Specialist, Chief Radgrad, Chovar Psychic, Commando Specialist, Cypher Specialist, Drone, Enforcer, Enforcer Engineer/Medic/Specialist, Enforcer with Burst Laser, the "(Strike Team)" variants, Pathfinder Specialist, Rebel Commander, Rebel Specialist, Sphyr Loader, Stage 2A, Stage 3A Loader, Stage 3A Specialist, Steel Warrior variants, The Survivor, Wrath. They stay in `images/units/` for Firefight unit data later.
- Pictures never appear in the Deadzone printout.

## Deadzone faction colors and resume

- DZ_FAC_COLORS in src/app.html maps each Deadzone faction id to a color. Factions shared with Epic Warpath reuse FAC_COLORS (the-plague uses the Plague color). Matsudan (#ee7f9f), Mazon Labs (#4fd1b0), Nightstalkers (#9aa5ff) and Rebs (#c9b48a) are guesses, picked light enough for the dark #111 text on primary buttons.
- renderTeams sets --fac from the open list's faction, else dzNav.fac (faction and team pages), else the default amber on Home. renderSoon resets --fac to amber.
- Faction, list and team cards carry the class dz-fac and --c set to their faction color (colored name and left border). The New list dialog's faction buttons use the same --c.
- dzGo stores the id of any list it opens under localStorage ewp_dz_current_v1. dzResumeNav returns that list's nav, or Home when no stored list exists (none yet, or it was deleted). It runs at start-up and when the game selector switches to Deadzone, so Deadzone opens to the last opened list the way Epic Warpath does.
- Printouts are unchanged and use no faction color.

## Deadzone list page layout (v1.3, phase 1 of matching Epic Warpath)

- The open list uses the same .panel and .ph heading markup as Epic Warpath: "Units" (with points in the heading) in #colList, "Add Units" (.panel.picker, sticky heading) in #colAdd and "Summary" in #colInfo. Panel content sits in .dz-body. Home, faction and team pages still use .dz-wrap.
- The main grid is shared, so the open list shows 2 columns below 1360px (Summary drops under Units) and 3 columns from 1360px, the same as Epic Warpath. Phones show one column chosen by the bottom tabs.
- The list page has no Back button. Faction and team pages keep theirs. Other lists are reached through My Lists.
- Bottom tabs for both games read Units (with points), Add Units, Summary, Dice, Rules. The empty list shows an "Add units" button on phones (data-goadd) that opens the Add Units tab, like Epic Warpath's empty company.
- Deadzone Summary keeps its own content (type counts, composition issues, keywords); Epic Warpath's stat tiles, stratagems and Command Dice have no Deadzone equivalent.

## Deadzone Add Units cards (v1.4, phase 2)

- dzCatalogueHtml groups catalogue entries by base name (one row per unit, all loadouts inside) and lists them under type headings in the order Leaders, Troops, Specialists, Support, Living Legends, then Other, using the Epic Warpath .grp swatch colors (DZ_TYPE_VAR, DZ_TYPE_LABEL).
- Each unit is a details.dz-addunit whose summary reuses the Warpath .prow markup: .thumb picture (hatched box when there is none), name, type, points and VP or range, loadout count, a .why line when it cannot be added, the points (lowest with + when loadouts differ) and a + button.
- The + button adds the selected loadout (the first one until the card is opened and changed) with no equipment. Its click calls preventDefault so it does not open the card. Disabled buttons show the reason in the row.
- Opening the card shows the loadout select, the full profile and the Add to list button, as before. dzRefreshAdd updates both buttons, the row's greyed state and its .why text when the loadout or equipment changes.
- dzOpenAdd keeps which cards are open (by base name, captured with a toggle listener on main) so they stay open after adding a unit.
- The sticky Add Units heading now has a panel background so rows don't show through it (Epic Warpath too).

## Deadzone list polish (v1.5, phase 3)

- renderTeams sets the class dz-nolist on #app when no list is open (Home, faction and team pages). It hides the empty #bar and the Add Units and Summary tabs, since there is nothing to add to. renderGame removes it so Epic Warpath is not affected.
- dzLoadSel remembers the loadout picked in each Add Units card (by base name). The card keeps that loadout, its + button adds it and the row shows its points after the list re-renders.
- A thumbnail that fails to load is swapped for the hatched empty box instead of leaving a gap.
- The printout drops empty weapon keywords (some catalogue entries have ", ," in their keyword text). Print check v1.5: a 5-unit Enforcers list prints on one Letter page with no pictures.

## Deadzone black picture backgrounds (v1.6)

- The 111 white-background photos in `images/units/` were turned to black backgrounds with `src/blackbg.py` (stage-1a was already dark and was left alone). Originals are kept unchanged in `images/units-original/`; to revert, copy them back over `images/units/`.
- Method: take the median border colour as the background, flood fill from the image edges over light, low-colour, low-edge pixels close to that colour, also clear large enclosed background patches (gaps between legs and arms), set them to black, then subtract the white tint from a 2-pixel ring around the model so no white halo is left.
- Default settings: tol 34, gmax 22, lmin 170, cmax 32. stage-3a-loader has a pale blue gradient backdrop and used tol 45, gmax 26, lmin 150, cmax 50.
- Run: `python3 src/blackbg.py <out dir> <files>` (needs numpy, scipy, Pillow).
- Store-linked pictures in `src/dz_images.json` (about 70 URLs on manticgames.com, myminifactory, deathwatchstudios, geekdo) still have white backgrounds: the build environment cannot download from those hosts. Doing them needs those hosts allowed, then download into `images/units/`, run the script, and point the JSON at the local files.
- Trial before/after (8 pictures, method A edited files vs B display-only SVG filter) chosen by Ian on 11 Dec 2026: A, uploaded pictures only.

## Wiki entity list (phase 4, not built yet)

- src/wiki_entities.json is the draft list of entity pages (people, places, species, events, organisations, technology, named weapon families, vehicles) with name, type, aliases, note, status and mentioned_in. It is not read by build.py yet.
- plans/wiki-entity-review.csv is the same list for Ian to mark Y/N; plans/wiki-entity-review.md explains it; plans/wiki-and-missions-plan.md is the phased plan.
- Rule from Ian: if two names sound like the same person or thing, they are one entry with aliases.
