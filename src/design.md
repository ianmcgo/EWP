
## Deadzone scenario maps

- Each scenario section in src/deadzone_rules.json carries an "img" key naming a file in src/maps/ (s01.jpg to s20.jpg, volcano.jpg, crossroads.jpg, sliding.jpg, multiplayer.jpg, multimat.jpg).
- src/build.py embeds each map as a base64 JPEG data URI and prepends it to the section body as a figure.dzmap, so index.html stays a single file.
- Maps are cropped from the rulebook photos. The s01 to s20 maps were straightened using an automatic tilt estimate and checked by eye; crop boxes are not recorded in the repo.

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
