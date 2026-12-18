---
name: combat-vfx-pack
description: Use when adding hit, impact, slash, smoke, aura or trail effects to Dexter and Wyatt's Roblox MMORPG with the 100+ Combat VFX Pack: picking an effect, playing it from code, recolouring or scaling it.
---

# 100+ Combat VFX Pack

The pack has 96 effect templates and 5 weapon-trail templates (2,073 particle emitters, 27 beams, 11 trails). The source file is `assets/CombatVFXPack.rbxm`.

## Files

- `assets/CombatVFXPack.rbxm`: the pack exactly as it was exported from Studio.
- `reference/vfx-catalog.md`: every effect with its ID, a guessed kind, its colours, emitter count, particles per play and duration. Read this first when picking an effect.
- `reference/vfx-catalog.json`: the same data plus texture asset IDs and showcase positions, for scripts.
- `reference/vfx-breakdown.md`: the study of the pack. It covers how the effects are built, starting values per layer type, effect families, the most reused textures, and a layer-by-layer breakdown of every effect. Read it before building or tuning an effect of your own.
- `reference/vfx-breakdown.json`: every layer of every effect with its role, timing and key settings.
- `reference/vfx-visual-study.md`: what every effect actually looks like. It has a Studio render of each one frozen at three moments, notes on what you see, best picks by use (M1 hits, ults, slashes, landings, auras...), and bugs found while rendering. **Start here when picking an effect.**
- `reference/visuals/`: the renders. There is one image per effect in `effects/`, contact sheets of 12 effects each, and `notes.tsv`.
- `reference/vfx-timelines.png`: one chart showing when each layer type is visible in all 96 effects.
- `scripts/VFXPlayer.lua`: client ModuleScript that plays a template by name.
- `scripts/RenameTemplates.lua`: one-time Command Bar script that names the templates `VFX_001`… / `TRAIL_01`… to match the catalog.
- `tools/`: scripts that rebuild every reference file after the pack changes (they need `pip install lz4 zstandard matplotlib`):
  1. `python3 tools/rbxm_parse.py assets/CombatVFXPack.rbxm tree.json`
  2. `python3 tools/catalog.py tree.json reference/vfx-catalog.json reference/vfx-catalog.md`
  3. `python3 tools/breakdown.py tree.json reference/vfx-catalog.json reference/vfx-breakdown.md reference/vfx-breakdown.json`
  4. `python3 tools/timeline_chart.py reference/vfx-breakdown.json reference/vfx-timelines.png`
  5. After new Studio captures (`VFX_###.jpg`, three frozen copies left to right): `python3 tools/visual_sheets.py <captures> reference/visuals/notes.tsv reference/vfx-breakdown.json reference/visuals`

## One-time setup in Studio

1. Insert `assets/CombatVFXPack.rbxm` (right-click ReplicatedStorage, then **Insert from File**).
2. Select the inner `100+ Combat VFX Pack` folder (the one holding the `VFXTemplate` parts) and run `scripts/RenameTemplates.lua` in the Command Bar.
3. Rename that folder to `VFX` and make sure it is a direct child of ReplicatedStorage. Delete the `Platform` folder and the `ThumbnailCamera`: they are only the showcase stage.
4. Add `scripts/VFXPlayer.lua` as a ModuleScript `ReplicatedStorage.VFXPlayer`.

## How the effects work

Every template is an invisible Part. Its Attachments hold the ParticleEmitters, and a few templates also have Beams or lights. Emitters are configured through attributes rather than `Rate`:

| Attribute | Meaning |
|---|---|
| `EmitCount` | particles to `:Emit()` |
| `EmitDelay` | seconds to wait before emitting |
| `EmitDuration` | if > 0, enable the emitter for this long instead of a single burst |
| `TimeScale_Start/End/Duration` | tween the emitter's `TimeScale` (slow-mo hit-stop look) |
| `Recolor`, `Colorable`, `recolorable`, `customColor` | the emitter is meant to take a custom colour |

`VFXPlayer.Emit` follows these attributes. Never just set `Enabled = true` on the whole template: the effect will loop and look wrong.

## Playing an effect

Run effects on the **client**. The server validates the hit, then fires one RemoteEvent to all clients with the effect name and CFrame. Never let a client tell other clients what to play.

```lua
-- server, after a hit has been validated
VFXRemote:FireAllClients("VFX_014", targetRoot.CFrame)

-- client
local VFXPlayer = require(ReplicatedStorage.VFXPlayer)
VFXRemote.OnClientEvent:Connect(function(name: string, cf: CFrame)
	VFXPlayer.Play(name, cf)
end)

-- options
VFXPlayer.Play("VFX_005", cf, { Color = Color3.fromRGB(80, 160, 255), Scale = 1.5 })
VFXPlayer.Play("VFX_030", root.CFrame, { AttachTo = root })            -- follows the player
VFXPlayer.Play("TRAIL_05", sword.Handle.CFrame, { AttachTo = sword.Handle, Lifetime = 0.6 })
```

## Picking an effect

1. Open `reference/vfx-visual-study.md` and use its "Best picks by use" table and renders. The catalog below is the numeric view.
   Open `reference/vfx-catalog.md` to filter by kind and colour.
   - **light hit** (14): M1 / basic attack hits.
   - **medium impact** (40): heavy hits, finishers, landings, ground slams.
   - **heavy impact / ult** (35): ults and awakening moves. Some have more than 100 emitters, so only play a few at once.
   - **aura / looping** (6): power-ups and charged states. These have Enabled layers, so attach them with `AttachTo` and give them a `Lifetime`.
   - **slash / beam** (1): VFX_044, built from curved Beams.
   Effects in the same family (`vfx-breakdown.md`, section 5) are one design in different colours or strengths.
2. The kinds were guessed from emitter settings, not from the pack author. Preview before you commit: in Studio, drop `VFXPlayer.Play("VFX_0xx", workspace.SpawnLocation.CFrame + Vector3.yAxis * 5)` into a test script.
3. When an effect turns out to be different from its listed kind, fix the row in `vfx-catalog.md` so the catalog keeps improving.

## What the study found (use this when building your own effects)

Full numbers are in `reference/vfx-breakdown.md`.

- **Layers instead of particle count.** The median effect stacks about 15 layers, and each layer emits only 2 to 5 big particles.
- **One frame, staggered lifetimes.** Nearly every layer fires at once. The phases come from lifetimes:
  - flash: about 0.1 s
  - shockwaves and sparks: 0.3 to 0.7 s
  - smoke and debris: about 1 s
- **No anticipation.** No effect has a wind-up. Charge-ups need their own layer, or another effect played before the hit.
- **Dark layers.** Negative LightEmission (-1 to -5) on about 390 emitters gives the black contrast under bright cores.
- **Flat sprites.** VelocityPerpendicular orientation with a near-zero Speed lays rings and crescents flat, aimed along the emission direction.
- **Snap.** Drag stops fast bursts, Squash turns sprites into streaks, and the `TimeScale_*` attributes add a slow-motion moment.

## Known bugs in the pack

- Two textures fail to load (`106926966774026` isn't approved for your game; `14687560696` also fails). They show as white squares in VFX_002, 045, 046 and 088. Replace or delete those emitters.
- Ten templates (002, 008, 018, 019, 020, 033, 034, 047, 051, 074) hold a nested Part. Move every BasePart when you place a clone, not just the root.
- 045, 046, 086 and 092 are directional. Aim the CFrame along the attack.
- 018, 022 and 050 peak late (about 0.9 s), so fire them slightly early.

## Performance rules

- Check `total_particles_per_play` in the catalog. Above about 200 counts as heavy, so don't spam those on M1s.
- Cap simultaneous heavy effects per client (for example, skip an ult effect when 3 are already active in `workspace.ActiveVFX`).
- Skip effects whose CFrame is far from the camera (more than about 300 studs).
- `Debris` cleans up every clone. Don't parent templates into the workspace permanently.
