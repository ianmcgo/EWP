
## Deadzone scenario maps

- Each scenario section in src/deadzone_rules.json carries an "img" key naming a file in src/maps/ (s01.jpg to s20.jpg, volcano.jpg, crossroads.jpg, sliding.jpg, multiplayer.jpg, multimat.jpg).
- src/build.py embeds each map as a base64 JPEG data URI and prepends it to the section body as a figure.dzmap, so index.html stays a single file.
- Maps are cropped from the rulebook photos. The s01 to s20 maps were straightened using an automatic tilt estimate and checked by eye; crop boxes are not recorded in the repo.

## Deadzone pre-constructed teams

- src/dz_teams.json holds the printed 200-point Deadzone lists (eight unique teams). build.py injects it as DZ_TEAMS.
- GAMES.dz has teams: true. render() then calls renderTeams(), which shows the team selector and a read-only team sheet, with the Epic Warpath builder chrome hidden through the nogame class.
- Team points and VP are computed from the unit data and match the printed totals.
- Custom Deadzone list building needs the full Deadzone unit catalogue, which is not in the app yet.
