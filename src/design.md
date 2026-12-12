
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

## Deadzone dice roller (v1.13)

- renderDice hands off to renderDzDice when game is "dz". Menu: D8 Test and Command, plus the shared 3D and Sound toggles. Epic Warpath's roller is unchanged.
- The roll log key depends on the game (logKey: ewp_dice_log_v1 or ewp_dz_dice_log_v1). loadLog reloads it when openDice sees the game changed, and resets dview to the menu.
- D8 Test reuses dice.n, dice.need and rollD8 with dice.explode forced on (Exploding 8s is a core Deadzone rule). "Re-roll one missed die" (kind re1, rerollOneMiss) re-rolls the lowest miss not already re-rolled (dice.last.rr1 keeps the indexes), adds a new exploding chain if it rolls an 8, and throws only that die and its bonus dice in 3D. Dice style "Match my list" uses the open Deadzone list's faction (the-plague maps to plague).
- Command: count is 3 + the highest Tactician(n) among the open list's units (the rule says only the highest counts). The stepper sets dzd.cmdN; "Use my list" clears it. Settings in ewp_dz_dice_v1 (cmdN, half, fac).
- After a roll, phase "reroll" lets you tap dice to select (dzd.sel) and re-roll them once (kind dzre), or Keep all. "Fewer than half my Strike Team left" skips straight to phase "spend". In phase spend a tap toggles a die spent (greyed, struck through). Each rolled result also gets a fold-out with its rule text, read at run time from the Deadzone rules chapter "Command Dice" (section title = face.rule).
- Faces come from Ian's symbol key (11 Dec 2026): +1 Model, Dice Symbol, Move, Shoot, Fight, Mantic Splat!. Assumed mapping to the rulebook: Move = Advance, Fight = Assault, Mantic Splat! = Special Order. The faces list shows "rulebook: ..." beside the three that differ. One face per result per die.
- src/dz_dice.json holds faces (id, label, rule, img), generic colours (white body, black ink, as in the key) and factions (empty). build.py turns every img path (relative to images/dice/) into a PNG data URI and injects it as __DZDICE__.
- Symbols are 128 px alpha masks (black with alpha) in images/dice/generic/, cropped from the key. The panel shows them with CSS mask-image over var(--ink) on a var(--body) tile (.dzf), so any ink/body colour works without new art.
- 3D: Command Dice reuse the cube (kind "cmd", color "DZ"). refreshDzMats tints each mask with the ink colour on a canvas and draws it on the body colour; cached by dice set id. play3D waits for the mask images to load first.
- Per-faction dice: add an entry to factions in dz_dice.json, e.g. "enforcers": {"body": "#...", "ink": "#...", "img": {"model": "enforcers/model.png", ...}}. Missing faces fall back to generic. dzDiceFac picks the open list's faction, then dzd.fac, then dzNav.fac. No faction sets exist yet: Ian has not supplied faction face pictures, and none were found online.
- Tested v1.13 at 1400 px and 390 px: menu, Command roll in 3D, re-roll selected, spend, D8 test with re-roll one miss, rules link, and Epic Warpath roller still showing its own menu and log.

## Firefight (v1.21)
- Source: Ian's Firefight-Free-Rules PDF, 6 pages: p.1 intro lore, then rulebook pp.48-52 (Missions setup and the two Battle Missions Meeting Engagement and Occupation). Narrative Missions and other Battle Missions were not in the pages, so they are not in the app.
- Wiki: Firefight game article gains "The galaxy at war (Firefight rules)". GCPS, Forge Fathers, Asterians, Marauders, Veer-myn, Enforcers, The Plague and Council of Seven gain "From the Firefight rules", src "Firefight Rules, introduction (p. 1)".
- Rules: src/firefight_rules.json (same shape as deadzone_rules.json, `g` empty). Maps cropped from PDF p.6 at 150 dpi into src/maps/ff-meeting-engagement.jpg and ff-occupation.jpg.
- Builder: GAMES.ff has `ff: true`; render() calls renderFF(). All Firefight code is the ff* block before newList() in app.html. It reuses the Deadzone classes (dz-wrap, dz-grid, dz-card, panel, grp) and the Epic Warpath faction colors (FAC_COLORS). Screens: home (factions + my lists), faction page, list page (Units / Add Units / Summary tabs, points bar). Click handling goes through ffClick (data-ff* attributes), called first by the main click listener when game is ff.
- Storage: lists in ewp_ff_lists_v1, last open list in ewp_ff_current_v1 (resumes on load and on game switch). List shape {id, name, faction, limit, units: [{name, type, pts, us}], updated}.
- Factions are the seven named on p.1 (Asterians, Enforcers, Forge Fathers, GCPS, Marauders, Plague, Veer-myn). Unit types Command, Troop, Specialist, Support come from the Missions text. Points choices 750-2000, default 1000 (guess from the p.48 game sizes).
- Missing: unit profiles and Strike Force building rules (Force Lists book). Add Units shows empty type groups until that data exists. No composition checks yet; status only checks the points limit. Print is text only (no pictures). Dice button still opens the Epic Warpath roller.
- Tested 1280 px and 390 px: home, faction, new list, points change, resume after reload, game switching, Missions button, print popup.

## Firefight units (v1.22)
- Source: Ian's saved Mantic Companion Firefight builder page (.mht, Asterians list). src/ff_parse.py <page.html> <out.json> reads the left-hand unit listing (33 units). The .mht must first be unpacked to its text/html part (python email module). Only Asterians are in the page; other factions need their own saved page, parsed the same way and added under their faction id in src/ff_units.json.
- Unit shape: id (Companion unit id), name, type, pts (base), stats SP SH AS AR HP NE HE BASE US, kw, orders, cmd (Commander Orders), note (Special text), max (from "[1]" in the name), comps. Component: n, opt (* in name), x (base count), drone, w weapons [{n, r, d, ap, k}], extra (points per added model) with extraKind optional (starts at 0) or more (adds to x), up (per-model weapon swaps {n, p, w}), gup (global swap: p[k-1] is the cost for k models).
- Tactician cube colors come from the Companion icon colors: gray = Black, orange = Orange, green = Green.
- Lists store units as {cid, fac, sel: {componentIndex: {n, u, g}}}; cost and models are worked out from ff_units.json at render time. Add Units adds the default loadout; options are changed on the Units tab selects (data-ffopt idx:comp:kind). Changes that go over the points limit are undone with a toast.
- Factions now follow the Companion list: Asterians, Enforcers, Forge Fathers, GCPS, Marauders, Mazon Labs, Nameless, Nightstalkers, Plague, Veer-myn ("Asterians (Old)" skipped). Colors reuse FAC_COLORS, then DZ_FAC_COLORS.
- Not done: keyword and order descriptions (the Companion locks them behind a subscription, so none were in the page), Strike Force slot rules (the page only shows "Current Slots Available" without the formula), unit pictures, custom unit names.
- Tested 1280 px and 390 px: add units, limit-1 unit blocks a second copy, option selects change points and model counts, print (no pictures), share text.

## Firefight units, more factions (v1.23 to v1.29)
- Enforcers (26 units), Forge Fathers (28), GCPS (27), Marauders (29, v1.24), Mazon Labs (29, v1.25), Nameless (20, v1.26), Nightstalkers (23, v1.27), Plague (27, v1.28), Veer-myn (30, v1.29) parsed with src/ff_parse.py from Ian's saved Companion pages, unchanged parser. After parsing, a trailing "[n]" in the name is removed and stored as max (same as Xyressa Dawnstrike). "(BETA)" is kept in names because the Companion marks those units as beta.
- Adding a faction: unpack the .mht text/html part, run ff_parse.py, strip "[n]" into max, store the list under the FF_FACTIONS id in src/ff_units.json. No app code change needed.
- Notes such as "the second upgradeable model only at 5+ (or 8+) models" are shown as text only; the builder does not enforce them.
- All ten Companion factions now have units (v1.29).
- Tested 1280 px and 390 px: every unit of the three factions added, every option select set to its last choice, no script errors.

## Firefight sourcebook (v1.30+)
- Source: Ian's 03_warpath_firefight_edited.pdf (70 pages, older Warpath Firefight edition, printed pp. 4-150). Ian: use lore, black boxes, army summary pages, missions and model pictures; never its general rules or unit stats.
- v1.30 wiki: "From the Firefight sourcebook" sections (condensed rewrites) on Firefight, Asterians, Enforcers, GCPS, Marauders, The Plague, Veer-myn, Forge Fathers. Black boxes were found by rendering pages and keeping text blocks on dark backgrounds. The book has no Forge Fathers summary page, so their section uses the p. 8 story text and the p. 33 mission quote. Faction orders and secondary objectives on the summary pages are rules of the old edition and were left out.
- v1.31 rules: chapter "Classic Missions (older edition)" in src/firefight_rules.json: the old Victory Points system (pp. 29-31, needed to play the missions), the D66 Secondary Objectives table, faction objectives 61-66 (only Asterians, Enforcers, Plague, Veer-Myn have them in the book) and the six missions (pp. 32-37) with maps src/maps/ff-classic-*.jpg, cropped at 150 dpi by finding the red deployment-zone pixels. Mission quotes are shortened. The Missions button still opens the current Battle Missions chapter.
- v1.32 pictures: src/ff_images.json maps {faction: {unit name: image path}}; build.py copies it to each unit as img. Add Units shows it as the row thumb, and the unit card (Add Units and Units tabs) shows it at the top (.uimg). ffPrint never shows pictures. 87 units have a picture, 32 of them new files in images/ff/ (PDF cutouts: the sourcebook's model photos carry alpha masks, extracted with PyMuPDF, put on black, trimmed, 8 px pad, WebP q88). The rest reuse Ian's single-model photos in images/units/ (preferred when both exist).
- Guessed matches (old book names vs Companion names): Narsa = Narsa support drone, Weapon Platforms = Plasma Vortex drone, Chroma Force Platform = the p. 25 flyer, Forge Lord = "Huscarl in Aesir Armour" (Forge Lord page), Marine Major = Corporation Colonel, Stage 3A Lieutenant = 3rd Gen Alpha, Pathfinder Lieutenant = Pathfinder Sergeant photo, Enforcer Operatives = plain Enforcer photo, Enforcer Heavy Support = HMX-32 Enforcer, Maligni = Veer-Myn Maligni. No picture for units the book and the zip do not show (Nightstalkers and Nameless have none).
