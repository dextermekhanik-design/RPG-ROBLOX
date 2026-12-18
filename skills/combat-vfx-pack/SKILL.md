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
- `scripts/VFXPlayer.lua`: client ModuleScript that plays a template by name.
- `scripts/RenameTemplates.lua`: one-time Command Bar script that names the templates `VFX_001`… / `TRAIL_01`… to match the catalog.
- `tools/rbxm_parse.py` and `tools/catalog.py`: rebuild the catalog after the pack changes. Run `python3 tools/rbxm_parse.py assets/CombatVFXPack.rbxm tree.json`, then `python3 tools/catalog.py tree.json reference/vfx-catalog.json reference/vfx-catalog.md`. They need `pip install lz4 zstandard`.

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

1. Open `reference/vfx-catalog.md` and filter by kind and colour.
   - **small hit spark**: M1 / basic attack hits.
   - **impact burst**: heavy hits, finishers, landing.
   - **big impact / ultimate**: ults and awakening moves. These have 15 to 116 emitters, so play them only a few times at once.
   - **smoke / dust**: dashes, ground slams, knockback landings.
   - **beam / slash**: beam and slash moves.
2. The kinds were guessed from emitter settings, not from the pack author. Preview before you commit: in Studio, drop `VFXPlayer.Play("VFX_0xx", workspace.SpawnLocation.CFrame + Vector3.yAxis * 5)` into a test script.
3. When an effect turns out to be different from its listed kind, fix the row in `vfx-catalog.md` so the catalog keeps improving.

## Performance rules

- Check `total_particles_per_play` in the catalog. Above about 200 counts as heavy, so don't spam those on M1s.
- Cap simultaneous heavy effects per client (for example, skip an ult effect when 3 are already active in `workspace.ActiveVFX`).
- Skip effects whose CFrame is far from the camera (more than about 300 studs).
- `Debris` cleans up every clone. Don't parent templates into the workspace permanently.
