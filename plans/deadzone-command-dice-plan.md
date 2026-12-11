# Deadzone command dice: plan

Status: plan only, nothing built yet. 11 Dec 2026.

## What the app does today

- The Dice tab is the same for both games. `renderDice` has no game check, so on Deadzone it shows the Epic Warpath roller: D8 attack roll, Command (Black, Orange, Green dice with sword faces), Targeting Die and Battle Scenario.
- Epic Warpath Command Dice are cubes (`BoxGeometry` in the 3D view) with faces drawn on canvases by `faceCanvas` from the face settings (`ewp_dice_v2`). The roll log is `ewp_dice_log_v1`. Re-rolls are one per Command Unit.
- None of that matches Deadzone: wrong dice, wrong faces, wrong dice count, wrong re-roll rule.

## Deadzone Command Dice rules (from src/deadzone_rules.json and the free 3rd edition rules)

- Command Dice are 6-sided with a symbol on each face. Six results exist: +1 Model, Dice Symbol, Advance, Shoot, Assault, Special Order. With six faces and six results, each face is one result (assumed; the rules never print a face count per result).
- Roll 3 Command Dice plus Tactician(n) from your team (keyword in the catalogue, e.g. `Tactician(2)`).
- Re-roll: once per round, re-roll any number of your Command Dice. Lost if fewer than half your Strike Team (by model count) is still on the table.
- Spend: each die is discarded when used; unspent dice are lost at the end of the round. Any result can be spent to buy a re-roll of one die in a Fight, Ranged or Survive test.
- Special Order face does whatever the team's Leader's Special Order says.

## What I could not find (needs Ian)

- **Per-faction face pictures.** Mantic currently sells one Deadzone Command Dice Pack: 6 black dice with white symbols, same for everyone. Their per-faction dice sets (Asterians blue, Enforcers red, Forge Fathers orange, GCPS olive green, Marauders green, Nameless pink, Plague brown, Veer-myn yellow) are D8s, not Command Dice. I found no source showing different Command Dice symbols per faction, so I will not invent them.
- To build faction dice I need, for each faction: a clear straight-on photo or drawing of all 6 faces (plus which result each face is), and the die body colour. Phone photos are fine; I will crop and clean them onto the die. Missing factions use the generic set.
- **Special Order text.** Catalogue leaders have an empty `orders` field (all 434 entries). Only the 9 pre-built teams have one. Showing "what does my Special Order do" on the die needs the force list text for each leader.

## Phases

### Phase 1: Deadzone gets its own dice roller (generic dice)
- `renderDice` checks the game. Deadzone menu: **D8 Test** and **Command**.
- D8 Test: number of dice, target (2+ to 8+), Exploding 8s always on (Deadzone rule), re-roll one die after the roll.
- Command: dice count = 3 + Tactician(n) from the open list (editable). 6 faces, one per result, drawn as simple plain icons with the result name under them (generic, not copied from Mantic art).
- After the roll: one "Re-roll Command" step where you tap the dice to re-roll, then confirm; a "Fewer than half my team left" switch turns it off.
- Spend tracker: tap a die in the result to mark it spent (greyed), reset each new roll. Rule text for the face shows on tap.
- Own log key (`ewp_dz_dice_log_v1`) so the two games' logs stay apart. 3D view reuses the existing cube and physics code with new face canvases.
- Size: medium (about one long session). Model: **Sonnet**. It is mostly reuse of existing roller code.

### Phase 2: Faction dice pictures (needs Ian's photos)
- New `src/dz_dice.json`: per faction id, body colour, symbol colour, and a picture for each of the 6 results. Factions with no pictures fall back to the generic set.
- Pictures stored as small 128 px WebP in `images/dice/<faction>/` and embedded as data URIs by build.py, so 3D textures load offline and the canvas never gets blocked by cross-site image rules.
- The roller picks the open list's faction. With no list open, a faction picker sits on the Command screen (remembered).
- `faceCanvas` draws the picture onto each face; textures are cached per faction and rebuilt when the faction changes. The flat (non-3D) results and the log show the same pictures.
- D8 Test can optionally use the faction D8 colour listed above (Matsudan, Mazon Labs, Nightstalkers and Rebs have no official D8 colour, so they use the app's faction colour).
- Size: medium. Model: **Sonnet**. Picture cleanup of Ian's photos is the slow part, not code.

### Phase 3: Special Order on the die
- Fill `orders` for catalogue leaders, then show the Leader's Special Order text when you tap a Special Order result.
- Needs the source text (force list pages or the rulebook). Size: small to medium depending on source.
- Model: **Sonnet** if the text is typed or copyable; **Opus** if it has to be read from scanned or two-column PDF pages.

Each phase: no code comments, notes in src/design.md, version bump with date and time, test desktop and 390 px, then push and merge to main.

## Open questions for Ian

1. Which dice do you mean by "different pictures for the different sides"? Your own faction dice (photos please), the faction D8 sets, or something else?
2. Should Deadzone keep a Targeting/Scatter roll? Deadzone scatter uses a D8 direction, not the Warpath Targeting Die. I left it out of Phase 1 unless you want it.
3. Is a single "re-roll Command" step enough, or do you want the spend tracker to also handle "buy a re-roll" from a test?
