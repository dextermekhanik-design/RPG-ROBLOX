# Combat VFX Pack: visual study

Every effect was rendered in Roblox Studio and frozen at three moments, shown left to right in each image:
- **0.06 s, 0.3 s and 0.9 s** for most effects: flash, shockwave, then linger.
- **0.03 s, 0.12 s and 0.35 s** for fast hits that are over before 0.3 s (marked in each image).

Contact sheets (12 effects each) are in `visuals/`, one image per effect in `visuals/effects/`, and the raw notes in `visuals/notes.tsv`. The captures were made in edit mode on a grey floor with the default sky, so the colours are slightly cooler than in a lit game scene.

## What the pack looks like

- **Mostly manga ink in white and black.** More than half the pack (54 of 96) is white flashes, white smoke and white shards, with black ink spikes and cracks for contrast (the negative-LightEmission "dark layers" from the breakdown). It reads as anime and matches the white-core, dark-base rule in your roblox-vfx-sfx quality bar.
- **Colour comes from the textures.** The coloured effects (red, orange, gold, blue, purple, cyan, pink, green) are mostly separate copies of the same design, not tinted versions. Only effects with Recolor or Colorable emitters should be recoloured in code.
- **Three clear phases.** The flash is gone by about 0.1 s, the ring, dome or debris peaks around 0.3 s, and smoke, embers or haze remain at 0.9 s. There is no wind-up in any effect.
- **Some effects peak late.** 018, 022 and 050 use EmitDelay and look biggest at 0.9 s. Fire them a little before the hit marker, or they look late.
- **Some play in a direction.** 045, 046, 086 and 092 shoot or skid to one side. Point the template along the attack (`CFrame.lookAt`) or they fire the wrong way.
- **Lots of near-duplicates.** 057-067 are ten white crescent swooshes that differ only by tilt; 011/012/013, 035/036/037 and 079/081 are colour swaps; 001/060 and 073/096 are the same slam. In practice the pack holds about 70 distinct looks.
- **The automatic kinds were wrong in places.** By eye: 009 is a held, steady pink burst rather than a light hit; 052 and 053 are huge slash streaks rather than small hits; 091 is a twinkle, not an aura; 048 is a rising light dome. Use the "Best picks" table below rather than the kind label when choosing.

## Bugs found while rendering

- **Textures that fail to load.** `rbxassetid://106926966774026` fails with "Asset is not approved for the requester", and `rbxassetid://14687560696` also fails to load. They are used by 11 emitters in VFX_002, 045, 046 and 088. Players see those layers as flat white squares or bars. Swap those textures for ones you own, or delete those emitters.
- **Nested parts.** VFX_002, 008, 018, 019, 020, 033, 034, 047, 051 and 074 hold a second Part inside the template. Moving only the outer part leaves the inner one behind, so the effect plays at the old spot. `VFXPlayer.Play` moves every part of the clone; if you write your own player, do the same.

## Best picks by use

| Use | Effects | Notes |
|---|---|---|
| Light M1 hits | 012, 023, 024, 090, 049, 095 | Small, readable, gone within about 0.3 s. 023 and 090 are the strongest manga-ink reads; 024 and 095 are the quietest. |
| Elemental M1 hits | fire 026, 030; electric 011, 077; purple 078; gold 025; red 010, 013, 029; blue 084 | Same size class as the light hits, with a colour. 077 (cyan lightning ring) and 078 (purple spike ring) read best. |
| Heavy hits and finishers | 003, 008, 017, 021, 035, 036, 037, 055, 071, 072 | A flash frame, then a shockwave dome or ring, then debris. 003 and 008 are the most anime (black ink plus white); 035-037 are one design in red, orange and blue. |
| Ults and big slams | 086, 088, 089, 094, 073, 096, 001, 060, 051 | 86 = directional pressure wave, 88 = biggest slam, 89 = crater ring with a smoke column, 94 = lightning crash. 001/060/073/096 are the white earth-slam family. |
| Sword slashes | 031, 032, 040, 041, 052, 053, 044 | Thin cut streaks (031, 032, 052, 053) for the hit frame; crescents (040, 041) for the swing itself. 044 is the only Beam-built slash. |
| Spins and swooshes | 039, 042, 043, 057, 058, 059, 061-067 | Flat or tilted crescent rings. 039 and 042 are pink and loud; 057-067 are ten white variants that differ only by tilt, so you only need 2-3 of them. |
| Landings, dashes and ground | 004, 006, 014, 015, 019, 020, 033, 070, 085, 092, 093 | Cracks and dust (004, 006), ground skids (014, 015, 092), spike eruptions (019, 020), wind rings (033, 070, 093). |
| Smoke and dust | 007, 083, 047, 089 | 083 is a long rolling dust bank for knockback; 007 is a cartoon poison poof; 047 is an ice and frost burst. |
| Blood and gore | 005, 027, 056, 068 | 005 splash, 027 splat, 056 blood mist, 068 embers and smoke. |
| Auras (looping) | 034, 048, 074, 075, 076 | Speed wisps (034), a light dome (048), wind (074, 076) and ink speed lines (075). Attach them to the character with a Lifetime. |
| Toon and comedy | 069, 082 | Flat comic POW stars. Per your Luffy skill these are Gear 5 only. |
| Sparkles and pings | 091, 084, 024 | Pickups, parries, glints. |

## Contact sheets

![sheet_001-012.jpg](visuals/sheet_001-012.jpg)

![sheet_013-024.jpg](visuals/sheet_013-024.jpg)

![sheet_025-036.jpg](visuals/sheet_025-036.jpg)

![sheet_037-048.jpg](visuals/sheet_037-048.jpg)

![sheet_049-060.jpg](visuals/sheet_049-060.jpg)

![sheet_061-072.jpg](visuals/sheet_061-072.jpg)

![sheet_073-084.jpg](visuals/sheet_073-084.jpg)

![sheet_085-096.jpg](visuals/sheet_085-096.jpg)

## Effect by effect

### VFX_001
![VFX_001](visuals/effects/VFX_001.jpg)

Earth slam in white: a pillar of white god-rays and star glints over a bright core, then a dome of white smoke with rock debris and a thin ground ring; soft smoke puffs linger.

*Frames: 0.06 / 0.3 / 0.9 s. 48 layers, 422 particles per play, about 4.4 s long.*

### VFX_002
![VFX_002](visuals/effects/VFX_002.jpg)

White shard starburst: a bright white needle explosion with ink flecks, then a small crater of debris and a fading ground ring. Some of its smoke and ring layers use textures that fail to load (see Bugs).

*Frames: 0.06 / 0.3 / 0.9 s. 118 layers, 258 particles per play, about 3.34 s long.*

### VFX_003
![VFX_003](visuals/effects/VFX_003.jpg)

Manga ink impact: jagged white and black spikes with black shards flying out, then a see-through dome shockwave over a black crack star on the ground.

*Frames: 0.06 / 0.3 / 0.9 s. 30 layers, 92 particles per play, about 2.62 s long.*

### VFX_004
![VFX_004](visuals/effects/VFX_004.jpg)

Ground-crack landing: a black spider-web crack decal, then cartoon brown dust clouds with ink outlines puff up while a faint ring spreads. Quiet, with no flash. Good for landings and stomps.

*Frames: 0.06 / 0.3 / 0.9 s. 6 layers, 14 particles per play, about 2.62 s long.*

### VFX_005
![VFX_005](visuals/effects/VFX_005.jpg)

Blood or red-energy splash: a red spiky burst with a black/white spike at its centre, then red droplets and splatter fly out over a dark crack. Crimson hit, Power or Sukuna style.

*Frames: 0.06 / 0.3 / 0.9 s. 21 layers, 70 particles per play, about 2.62 s long.*

### VFX_006
![VFX_006](visuals/effects/VFX_006.jpg)

Dust kick: small white puffs, then a brown outlined dust cloud inside two wide wind rings on the ground. A dash or landing ring.

*Frames: 0.06 / 0.3 / 0.9 s. 7 layers, 15 particles per play, about 2.62 s long.*

### VFX_007
![VFX_007](visuals/effects/VFX_007.jpg)

Toxic poof: a white cartoon cloud bursts with green droplets, then grey outlined smoke and a flicker of orange fire spikes. Poison or acid hit, or a comedic explosion.

*Frames: 0.06 / 0.3 / 0.9 s. 6 layers, 27 particles per play, about 1.5 s long.*

### VFX_008
![VFX_008](visuals/effects/VFX_008.jpg)

Ink pillar impact: a tall white flame spike with black ink edges inside white crescent swirls, then a glassy dome shockwave over a black ground splat with dark dust. A heavy ground punch.

*Frames: 0.06 / 0.3 / 0.9 s. 15 layers, 27 particles per play, about 2.62 s long.*

### VFX_009
![VFX_009](visuals/effects/VFX_009.jpg)

Pink-red spark starburst: a dense ball of pink streaks with a white-hot core, looking the same in all three frames (it keeps emitting). A crit or energy hit.

*Frames: 0.06 / 0.3 / 0.9 s. 5 layers, 5 particles per play, about 0.79 s long.*

### VFX_010
![VFX_010](visuals/effects/VFX_010.jpg)

Red crit glint: a sharp red four-point star flare with thin crescent swooshes, gone almost at once and leaving a small dark-red splat. The one-shot version of 009's look, sized for an M1.

*Frames: 0.06 / 0.3 / 0.9 s. 5 layers, 5 particles per play, about 0.59 s long.*

### VFX_011
![VFX_011](visuals/effects/VFX_011.jpg)

Yellow lightning hit: a jagged yellow and black spike burst, then black shard specks and a small rainbow-sheen distortion bubble that fades. Electric M1 hit.

*Frames: 0.06 / 0.3 / 0.9 s. 28 layers, 109 particles per play, about 2.62 s long.*

### VFX_012
![VFX_012](visuals/effects/VFX_012.jpg)

Same hit as 011 in white and black (manga ink): a spike burst, ink specks and a glassy ripple ring. A neutral M1 hit.

*Frames: 0.06 / 0.3 / 0.9 s. 28 layers, 109 particles per play, about 2.62 s long.*

### VFX_013
![VFX_013](visuals/effects/VFX_013.jpg)

Same hit as 011 in red and black: a red spike burst, then ink specks and a red-rimmed ripple. Red-themed M1 hit.

*Frames: 0.06 / 0.3 / 0.9 s. 28 layers, 109 particles per play, about 2.62 s long.*

### VFX_014
![VFX_014](visuals/effects/VFX_014.jpg)

Ground-skid impact: a flat white flash line hugging the ground with an X of crossed light blades, then rocks and streaks kicked up and a ground ripple. Wide and low, for a slam or slide.

*Frames: 0.06 / 0.3 / 0.9 s. 54 layers, 284 particles per play, about 1.8 s long.*

### VFX_015
![VFX_015](visuals/effects/VFX_015.jpg)

Lighter version of 014: the same flat ground flash and kicked-up debris with a ground swirl, but fewer rocks.

*Frames: 0.06 / 0.3 / 0.9 s. 27 layers, 142 particles per play, about 1.8 s long.*

### VFX_016
![VFX_016](visuals/effects/VFX_016.jpg)

Dark slam: black ink flame tongues and splatter over a black crack star, then brown outlined dust and wind rings. Shadow or cursed-energy ground hit, all negative-LightEmission ink.

*Frames: 0.06 / 0.3 / 0.9 s. 10 layers, 24 particles per play, about 2.62 s long.*

### VFX_017
![VFX_017](visuals/effects/VFX_017.jpg)

White crystal burst: a hard-edged white starburst of blades with a soft halo, then glassy crescent dome arcs and ink streaks that fade into arcs. A clean heavy punch, glassy rather than smoky.

*Frames: 0.06 / 0.3 / 0.9 s. 17 layers, 56 particles per play, about 1.5 s long.*

### VFX_018
![VFX_018](visuals/effects/VFX_018.jpg)

Delayed build-up blast: starts as a small white puff, then grows into a white and black ink explosion with crescent swirls, sparks and debris arcs at 0.3 to 0.9 s. It uses EmitDelay, so it peaks late. Good for a charged finisher.

*Frames: 0.06 / 0.3 / 0.9 s. 23 layers, 25 particles per play, about 1.15 s long.*

### VFX_019
![VFX_019](visuals/effects/VFX_019.jpg)

Ground spike eruption: a row of white ink-outlined rock spikes bursts up with a white flash and upward light streaks. At 0.3 s only a white geyser glow shows; the spikes return by 0.9 s (they re-emit). Earth spikes or an ice wall.

*Frames: 0.06 / 0.3 / 0.9 s. 52 layers, 105 particles per play, about 1.05 s long.*

### VFX_020
![VFX_020](visuals/effects/VFX_020.jpg)

Angled version of 019: the same white spike cluster and flash, tilted, with diagonal light streaks. Spikes burst out sideways, like a directional ground attack.

*Frames: 0.06 / 0.3 / 0.9 s. 52 layers, 105 particles per play, about 1.05 s long.*

### VFX_021
![VFX_021](visuals/effects/VFX_021.jpg)

Twin of 017: a white blade starburst with black ink shards, then crescent dome arcs and ink streaks, fading to a single arc.

*Frames: 0.06 / 0.3 / 0.9 s. 17 layers, 56 particles per play, about 1.5 s long.*

### VFX_022
![VFX_022](visuals/effects/VFX_022.jpg)

Delayed ink spark: a small white spark that grows into black ink flames and white star blades, peaking late (0.3 to 0.9 s). A small charged or cursed hit.

*Frames: 0.06 / 0.3 / 0.9 s. 8 layers, 24 particles per play, about 1.6 s long.*

### VFX_023
![VFX_023](visuals/effects/VFX_023.jpg)

Ink star hit: a big white needle starburst with a black ink core, then black dots and white slivers scattering out. A classic manga punch hit; reads instantly.

*Frames: 0.06 / 0.3 / 0.9 s. 8 layers, 84 particles per play, about 0.75 s long.*

### VFX_024
![VFX_024](visuals/effects/VFX_024.jpg)

White hit spark: a pinpoint that snaps into a white needle starburst inside a glowing ring, then a soft white halo ring that fades. Clean M1 hit or parry flash.

*Frames: 0.03 / 0.12 / 0.35 s. 5 layers, 25 particles per play, about 0.5 s long.*

### VFX_025
![VFX_025](visuals/effects/VFX_025.jpg)

Gold version of 024: a warm yellow needle starburst with jagged gold flecks in a ring, then a warm halo. Gold M1 hit, coin or holy-light ping.

*Frames: 0.03 / 0.12 / 0.35 s. 5 layers, 25 particles per play, about 0.5 s long.*

### VFX_026
![VFX_026](visuals/effects/VFX_026.jpg)

Orange fire pop: a small orange flame starburst with a ragged flame ring, then a soft orange glow puff. Fire M1 hit or ember impact.

*Frames: 0.03 / 0.12 / 0.35 s. 4 layers, 13 particles per play, about 0.3 s long.*

### VFX_027
![VFX_027](visuals/effects/VFX_027.jpg)

Blood splat: dark-red splatter clumps that spray and drift apart, with no glow. A gore or bleed hit (the first frame was empty in this capture; it starts a frame late).

*Frames: 0.03 / 0.12 / 0.35 s. 3 layers, 22 particles per play, about 0.67 s long.*

### VFX_028
![VFX_028](visuals/effects/VFX_028.jpg)

Red energy pop: a red spiky ring burst that swells into a soft red glow orb with a faint dark swirl. A red ki or blood-magic hit.

*Frames: 0.03 / 0.12 / 0.35 s. 13 layers, 24 particles per play, about 0.5 s long.*

### VFX_029
![VFX_029](visuals/effects/VFX_029.jpg)

Hot version of 028: a white-hot core inside a red spiky ring, swelling to a big white-pink glow. A stronger red energy hit.

*Frames: 0.03 / 0.12 / 0.35 s. 13 layers, 24 particles per play, about 0.5 s long.*

### VFX_030
![VFX_030](visuals/effects/VFX_030.jpg)

Orange version of 028/029: a gold-orange spiky ring burst swelling into a warm orange glow with a bright star core and dark swirl. A fire or ki hit.

*Frames: 0.03 / 0.12 / 0.35 s. 13 layers, 24 particles per play, about 0.5 s long.*

### VFX_031
![VFX_031](visuals/effects/VFX_031.jpg)

Red slash X: thin red blade streaks crossing in an asterisk, gone in about 0.15 s. A sword-cut hit marker; pairs well under a slash trail.

*Frames: 0.03 / 0.12 / 0.35 s. 3 layers, 3 particles per play, about 0.3 s long.*

### VFX_032
![VFX_032](visuals/effects/VFX_032.jpg)

Single red slash line: one thin red cut streak with a small pink ring at the contact point. A quick sword M1 hit.

*Frames: 0.03 / 0.12 / 0.35 s. 3 layers, 4 particles per play, about 0.3 s long.*

### VFX_033
![VFX_033](visuals/effects/VFX_033.jpg)

Wind vortex: a white star flash at the centre with flat wind rings, then many swirling white wind rings spreading outward along the ground with flecks. A tornado, dash-start or air-pressure ring.

*Frames: 0.03 / 0.12 / 0.35 s. 17 layers, 59 particles per play, about 0.5 s long.*

### VFX_034
![VFX_034](visuals/effects/VFX_034.jpg)

Speed wisps (looping aura): small white and black horizontal streak wisps flickering in place. A speed or dash aura; attach it to a moving character.

*Frames: 0.06 / 0.3 / 0.9 s. 3 layers, 45 particles per play, about 0.05 s long.*

### VFX_035
![VFX_035](visuals/effects/VFX_035.jpg)

Red explosion: a red and white spike starburst with flecks, then a dark-rimmed red fireball cloud with sparks, fading to a red haze with embers. A red ki blast impact.

*Frames: 0.06 / 0.3 / 0.9 s. 20 layers, 123 particles per play, about 1.2 s long.*

### VFX_036
![VFX_036](visuals/effects/VFX_036.jpg)

Orange/gold version of 035: a gold spike starburst, then a warm smoky fireball with sparks, fading to embers. Fire or golden ki blast.

*Frames: 0.06 / 0.3 / 0.9 s. 20 layers, 123 particles per play, about 1.2 s long.*

### VFX_037
![VFX_037](visuals/effects/VFX_037.jpg)

Blue version of 035: an icy blue-white spike burst with bubbles, then a blue-violet cloud with sparkles fading to blue haze. Ice, water or blue energy blast.

*Frames: 0.06 / 0.3 / 0.9 s. 20 layers, 123 particles per play, about 1.2 s long.*

### VFX_038
![VFX_038](visuals/effects/VFX_038.jpg)

Fire cross spark: an orange four-point flare that sprays fire sparks and grey smoke puffs, and keeps sparking at 0.9 s. Fire sword hit, gunshot or metal clash.

*Frames: 0.06 / 0.3 / 0.9 s. 25 layers, 476 particles per play, about 4.2 s long.*

### VFX_039
![VFX_039](visuals/effects/VFX_039.jpg)

Red-white whirlwind: wide flat spiral rings of white and hot-pink streaks spinning outward on the ground. A spin attack or vortex; bigger than its numbers suggest, so the three frames overlap.

*Frames: 0.03 / 0.12 / 0.35 s. 14 layers, 71 particles per play, about 0.8 s long.*

### VFX_040
![VFX_040](visuals/effects/VFX_040.jpg)

Pink crescent slash: a curved white-hot crescent with a pink-red rim and a dark smoke wisp, sweeping and fading. A sword slash; aim the template along the swing.

*Frames: 0.06 / 0.3 / 0.9 s. 16 layers, 98 particles per play, about 1.2 s long.*

### VFX_041
![VFX_041](visuals/effects/VFX_041.jpg)

Thin crescent slash: a white and pink curved arc, then a dark-red arc with black edges as it fades. A sharp sword cut or claw swipe.

*Frames: 0.06 / 0.3 / 0.9 s. 14 layers, 65 particles per play, about 1.2 s long.*

### VFX_042
![VFX_042](visuals/effects/VFX_042.jpg)

Pink spin ring: a flat hot-pink and white ring swirl lying on the ground that spins and opens, with a black-red trailing arc at the end. A spin-slash or whirlwind kick.

*Frames: 0.03 / 0.12 / 0.35 s. 9 layers, 33 particles per play, about 0.69 s long.*

### VFX_043
![VFX_043](visuals/effects/VFX_043.jpg)

White ink spin ring: a flat white and black ink ring swirl that unwinds into faint wind circles by 0.3 s. A neutral spin attack or landing swirl.

*Frames: 0.06 / 0.3 / 0.9 s. 15 layers, 44 particles per play, about 1.2 s long.*

### VFX_044
![VFX_044](visuals/effects/VFX_044.jpg)

Curved-beam slash: a white beam crescent swirl around a black and white ink blade spike, fading to faint arcs. The pack's only Beam-built slash; a thrust or stab hit.

*Frames: 0.03 / 0.12 / 0.35 s. 45 layers, 147 particles per play, about 0.76 s long.*

### VFX_045
![VFX_045](visuals/effects/VFX_045.jpg)

Directional thrust burst: a white spiky ring with ink blades and a long white lance streak shooting to one side, leaving a dark heart-shaped double swirl on the ground. A lunge or dash-strike; it plays along the template's facing. Two layers use the broken texture.

*Frames: 0.06 / 0.3 / 0.9 s. 38 layers, 38 particles per play, about 1.12 s long.*

### VFX_046
![VFX_046](visuals/effects/VFX_046.jpg)

Lighter thrust: a small ink spike at the origin with two white streak trails shooting out, then a dark ground swirl. A dash-punch or quick lunge. Also hit by the broken texture.

*Frames: 0.06 / 0.3 / 0.9 s. 33 layers, 41 particles per play, about 1.35 s long.*

### VFX_047
![VFX_047](visuals/effects/VFX_047.jpg)

Ice or glass shatter: white needle shards spike up in a cluster, then white frost chunks and mist spread on the ground. Ice spikes, a glass break or a frost landing.

*Frames: 0.06 / 0.3 / 0.9 s. 12 layers, 12 particles per play, about 1.5 s long.*

### VFX_048
![VFX_048](visuals/effects/VFX_048.jpg)

Rising light dome (looping aura): nothing at first, then a translucent half-dome of white light rays grows from the ground. A power-up, charge or shield-up aura.

*Frames: 0.06 / 0.3 / 0.9 s. 10 layers, 26 particles per play, about 1.2 s long.*

### VFX_049
![VFX_049](visuals/effects/VFX_049.jpg)

Plain white star pop: a flat white eight-point star flash, then a few white flecks; gone by 0.9 s. A simple M1 hit or block ping (looping layers, so it keeps flickering if left on).

*Frames: 0.06 / 0.3 / 0.9 s. 8 layers, 39 particles per play, about 1.0 s long.*

### VFX_050
![VFX_050](visuals/effects/VFX_050.jpg)

Wind-ball hit: a tiny spark that grows into a ball of white wind swirls with ink specks and a white lance streak at 0.9 s. It builds late; a wind or air-pressure punch.

*Frames: 0.06 / 0.3 / 0.9 s. 13 layers, 112 particles per play, about 2.7 s long.*

### VFX_051
![VFX_051](visuals/effects/VFX_051.jpg)

Big glass-shatter blast: a white dome of crescent arcs over a bright core with debris, then wide fields of white shard starbursts and mist. Large and showy, a heavy finisher; it spans about 60 studs.

*Frames: 0.06 / 0.3 / 0.9 s. 51 layers, 176 particles per play, about 3.54 s long.*

### VFX_052
![VFX_052](visuals/effects/VFX_052.jpg)

White slash streaks: two or three huge thin white blade streaks crossing, gone in about 0.1 s. A sword-slash hit flash; big on screen.

*Frames: 0.03 / 0.12 / 0.35 s. 2 layers, 2 particles per play, about 0.24 s long.*

### VFX_053
![VFX_053](visuals/effects/VFX_053.jpg)

Red version of 052: thick red-white blade streaks, gone in about 0.1 s. A red sword-slash hit.

*Frames: 0.03 / 0.12 / 0.35 s. 2 layers, 2 particles per play, about 0.24 s long.*

### VFX_054
![VFX_054](visuals/effects/VFX_054.jpg)

White wind burst: a small flash in a ball of white wind arcs that expands into a bigger swirl. An air or wind hit, or a dash-impact cloud.

*Frames: 0.06 / 0.3 / 0.9 s. 7 layers, 11 particles per play, about 1.5 s long.*

### VFX_055
![VFX_055](visuals/effects/VFX_055.jpg)

Pink shockwave hit: a pink-white ray burst with a dark ring and a glowing rune-like core, then a thin white ring and pink spark streaks flying out. A strong punch hit with a pressure ring; a cursed or magic punch.

*Frames: 0.03 / 0.12 / 0.35 s. 6 layers, 28 particles per play, about 0.43 s long.*

### VFX_056
![VFX_056](visuals/effects/VFX_056.jpg)

Blood burst: a black and red spiky splat that turns into a dark-red blood mist cloud with red droplets and a red glint. A gore hit or Blood Devil-style move.

*Frames: 0.06 / 0.3 / 0.9 s. 46 layers, 370 particles per play, about 2.15 s long.*

### VFX_057
![VFX_057](visuals/effects/VFX_057.jpg)

White ground swirl: a flat bright white crescent swirl on the ground that unwinds into faint wind rings. A dash start, landing or sweep kick.

*Frames: 0.06 / 0.3 / 0.9 s. 6 layers, 28 particles per play, about 1.2 s long.*

### VFX_058
![VFX_058](visuals/effects/VFX_058.jpg)

Ground swirl, a fuller version of 057: a double white crescent swirl on the ground fading into wind rings. Landing, sweep or spin start.

*Frames: 0.06 / 0.3 / 0.9 s. 12 layers, 56 particles per play, about 1.2 s long.*

### VFX_059
![VFX_059](visuals/effects/VFX_059.jpg)

Tilted crescent swoosh: a single bright white crescent tilted up off the ground, fading to wind rings. An upward sweep or uppercut swoosh (the same family as 057/058, rotated).

*Frames: 0.06 / 0.3 / 0.9 s. 6 layers, 28 particles per play, about 1.2 s long.*

### VFX_060
![VFX_060](visuals/effects/VFX_060.jpg)

Twin of 001 (earth slam): a white god-ray pillar with star glints, a white smoke dome with rocks, and a ring with sparkles lingering.

*Frames: 0.06 / 0.3 / 0.9 s. 48 layers, 422 particles per play, about 4.4 s long.*

### VFX_061
![VFX_061](visuals/effects/VFX_061.jpg)

Tilted crescent swoosh, nearly identical to 059: a white crescent arc fading to wind rings. A swing or uppercut trail.

*Frames: 0.06 / 0.3 / 0.9 s. 6 layers, 28 particles per play, about 1.2 s long.*

### VFX_062
![VFX_062](visuals/effects/VFX_062.jpg)

Same as 061 (a family duplicate): a tilted white crescent swoosh. Keep one of 059/061/062.

*Frames: 0.06 / 0.3 / 0.9 s. 6 layers, 28 particles per play, about 1.2 s long.*

### VFX_063
![VFX_063](visuals/effects/VFX_063.jpg)

Glass orb impact: a translucent glass bubble with ink ring swirls around it and dark wisps, then thin orbit rings and floating motes. A distortion-bubble hit (your vfx-sfx quality bar's "distortion bubble"); a barrier, shield break or ki-ball impact.

*Frames: 0.06 / 0.3 / 0.9 s. 22 layers, 63 particles per play, about 3.48 s long.*

### VFX_064
![VFX_064](visuals/effects/VFX_064.jpg)

Vertical ink ring swoosh: an upright white and black crescent ring with a crossing streak, fading to faint rings. An uppercut or vertical slash arc.

*Frames: 0.06 / 0.3 / 0.9 s. 16 layers, 62 particles per play, about 1.2 s long.*

### VFX_065
![VFX_065](visuals/effects/VFX_065.jpg)

Flat ink ring swoosh: a horizontal white ring arc with a black inner edge over wind circles. A sweep kick or horizontal slash ring (the same family as 064, laid flat).

*Frames: 0.06 / 0.3 / 0.9 s. 8 layers, 31 particles per play, about 1.2 s long.*

### VFX_066
![VFX_066](visuals/effects/VFX_066.jpg)

Diagonal ink ring swoosh (family of 064/065): a tilted white ring arc with an ink tip. A diagonal slash trail.

*Frames: 0.06 / 0.3 / 0.9 s. 8 layers, 31 particles per play, about 1.2 s long.*

### VFX_067
![VFX_067](visuals/effects/VFX_067.jpg)

Upright small ink ring (family of 064/065): a narrow vertical ring swoosh. A thrust or vertical cut accent.

*Frames: 0.06 / 0.3 / 0.9 s. 8 layers, 31 particles per play, about 1.2 s long.*

### VFX_068
![VFX_068](visuals/effects/VFX_068.jpg)

Ember blast: a small red-hot spark cluster, then a burst of dark-red sparks, embers and grey smoke puffs. A fire or explosive hit with a dirty, smoky finish.

*Frames: 0.06 / 0.3 / 0.9 s. 19 layers, 149 particles per play, about 2.0 s long.*

### VFX_069
![VFX_069](visuals/effects/VFX_069.jpg)

Comic impact star: a big flat white comic "POW" starburst with black jagged spikes behind, then a white and black cartoon smoke puff. Toon or comedic hit (Gear 5 style per your Luffy skill).

*Frames: 0.03 / 0.12 / 0.35 s. 5 layers, 23 particles per play, about 0.6 s long.*

### VFX_070
![VFX_070](visuals/effects/VFX_070.jpg)

Ground wind crater: a pale spiral of wind over a cracked ground spot, then a wide translucent smoke ring and drifting wind smoke. Low-contrast and soft; a landing or ground-pound with air pressure rather than light.

*Frames: 0.06 / 0.3 / 0.9 s. 20 layers, 106 particles per play, about 3.0 s long.*

### VFX_071
![VFX_071](visuals/effects/VFX_071.jpg)

Star flash to ink splat: a bright white cross-star lens flare with a light column, then a flat white ink splash burst with grey smoke flecks. A clean punch hit with a strong flash frame.

*Frames: 0.06 / 0.3 / 0.9 s. 27 layers, 135 particles per play, about 2.43 s long.*

### VFX_072
![VFX_072](visuals/effects/VFX_072.jpg)

Big white blast: a white-hot spiky core inside a glowing dome of light arcs with a black streak base, then white shard confetti and floating motes. A heavy energy hit or ult impact.

*Frames: 0.06 / 0.3 / 0.9 s. 75 layers, 436 particles per play, about 2.58 s long.*

### VFX_073
![VFX_073](visuals/effects/VFX_073.jpg)

Big earth slam: a huge white starburst with god-rays, then a spinning white smoke disc with rocks and a ring, then a lingering dirty smoke cloud with grey patches. The heaviest version of the 001/060 look; an ult landing.

*Frames: 0.06 / 0.3 / 0.9 s. 58 layers, 450 particles per play, about 4.4 s long.*

### VFX_074
![VFX_074](visuals/effects/VFX_074.jpg)

Wind aura (looping): soft white wind streams curling around a centre with small white wisps; it keeps swirling. A power-up or flight aura; attach it to a character with a Lifetime.

*Frames: 0.06 / 0.3 / 0.9 s. 29 layers, 70 particles per play, about 2.43 s long.*

### VFX_075
![VFX_075](visuals/effects/VFX_075.jpg)

Speed-line aura (looping): thin vertical black and white ink streak flickers that rise and flash. A dash, speed or "menacing" aura.

*Frames: 0.06 / 0.3 / 0.9 s. 5 layers, 6 particles per play, about 0.16 s long.*

### VFX_076
![VFX_076](visuals/effects/VFX_076.jpg)

Small wind wisps (looping aura): faint white wind curls and small flecks, building up over time. A subtle idle or charging aura; weak on its own.

*Frames: 0.06 / 0.3 / 0.9 s. 7 layers, 54 particles per play, about 2.43 s long.*

### VFX_077
![VFX_077](visuals/effects/VFX_077.jpg)

Cyan electric hit: a vertical white lightning slit that blows open into a spiky ring of black thorns around a white and cyan spark core. A lightning or electric punch (Killua style); very readable.

*Frames: 0.03 / 0.12 / 0.35 s. 6 layers, 30 particles per play, about 0.5 s long.*

### VFX_078
![VFX_078](visuals/effects/VFX_078.jpg)

Purple energy hit: a pink-violet diamond spark that bursts into a violet spike ring with a white core and dark spikes. Purple ki or cursed-energy hit (Gojo Purple, Frieza and so on).

*Frames: 0.03 / 0.12 / 0.35 s. 9 layers, 50 particles per play, about 0.5 s long.*

### VFX_079
![VFX_079](visuals/effects/VFX_079.jpg)

Golden sun burst: a bright yellow-orange core in a spiky flame ring, then a glassy orange ring holding spark motes that fade to embers. A fire, holy or Rengoku-style hit.

*Frames: 0.06 / 0.3 / 0.9 s. 44 layers, 332 particles per play, about 3.0 s long.*

### VFX_080
![VFX_080](visuals/effects/VFX_080.jpg)

Big flame shockwave: jagged orange flame arcs exploding outward around a burning core, then an orange ring full of embers and an ember cloud. A heavy fire impact or fire ult hit.

*Frames: 0.06 / 0.3 / 0.9 s. 18 layers, 96 particles per play, about 3.0 s long.*

### VFX_081
![VFX_081](visuals/effects/VFX_081.jpg)

Twin of 079 with a horizontal lens streak: a yellow core with a flame ring and a long orange flare line, fading to an ember ring. A fire hit with a cinematic flare.

*Frames: 0.06 / 0.3 / 0.9 s. 44 layers, 332 particles per play, about 3.0 s long.*

### VFX_082
![VFX_082](visuals/effects/VFX_082.jpg)

Comic POW (white): a big flat white comic starburst with a grey back layer, then a white spike ring of slivers. The same toon idea as 069, cleaner; Gear 5 or comedy hits.

*Frames: 0.03 / 0.12 / 0.35 s. 14 layers, 73 particles per play, about 0.6 s long.*

### VFX_083
![VFX_083](visuals/effects/VFX_083.jpg)

Dust cloud burst: a small white puff with flying debris, then a long rolling bank of white smoke clouds and wind slashes. Big landing, crash or knockback dust (it spreads wide; consider a bigger spacing).

*Frames: 0.06 / 0.3 / 0.9 s. 19 layers, 135 particles per play, about 2.96 s long.*

### VFX_084
![VFX_084](visuals/effects/VFX_084.jpg)

Blue star spark: a soft blue-violet glow orb with an eight-point star, then a small sparkle and a ring. A magic or ki ping, block flash or pickup sparkle.

*Frames: 0.06 / 0.3 / 0.9 s. 16 layers, 25 particles per play, about 1.0 s long.*

### VFX_085
![VFX_085](visuals/effects/VFX_085.jpg)

Ground shatter: a low white starburst flash skidding along the ground, then broken ground chunks and pale debris with a dark arc. A heavy ground slam or crater, smaller on screen than its numbers suggest.

*Frames: 0.06 / 0.3 / 0.9 s. 43 layers, 82 particles per play, about 2.42 s long.*

### VFX_086
![VFX_086](visuals/effects/VFX_086.jpg)

Shockwave punch: a big white flare fan and a white ring core blasting to one side with a wide pressure ring, then white rock chunks and motes fading. A heavy directional punch with a visible air-pressure wave; one of the best ult hits in the pack.

*Frames: 0.06 / 0.3 / 0.9 s. 25 layers, 98 particles per play, about 2.03 s long.*

### VFX_087
![VFX_087](visuals/effects/VFX_087.jpg)

Dome slam: a white upward flash, then a glowing half-dome of light arcs, then a misty dome with smoke. A big ground impact or barrier-burst.

*Frames: 0.06 / 0.3 / 0.9 s. 60 layers, 350 particles per play, about 2.75 s long.*

### VFX_088
![VFX_088](visuals/effects/VFX_088.jpg)

Mega slam: a blinding white ground flash with long light lances, ink dust and a long white horizon line, then a white explosion of shards with smoke and rock debris. The biggest single impact in the pack; an ult. One layer uses the broken texture (the hard horizontal white bar).

*Frames: 0.06 / 0.3 / 0.9 s. 121 layers, 438 particles per play, about 1.95 s long.*

### VFX_089
![VFX_089](visuals/effects/VFX_089.jpg)

Crater ring blast: a bright white jagged ring on the ground with a grey core and light spikes, then a big white smoke column rising inside the ring, then smoke drifting with debris. A ground-pound crater or meteor landing; very readable from above.

*Frames: 0.06 / 0.3 / 0.9 s. 23 layers, 225 particles per play, about 3.5 s long.*

### VFX_090
![VFX_090](visuals/effects/VFX_090.jpg)

White spike ring hit: a white puff ball that becomes a ring of white needle spikes with black thorn accents. A strong neutral M1 finisher.

*Frames: 0.03 / 0.12 / 0.35 s. 5 layers, 41 particles per play, about 0.5 s long.*

### VFX_091
![VFX_091](visuals/effects/VFX_091.jpg)

Twinkle: a soft white four-point star with small sparkles, gone almost at once. A pickup, "ding" or eye-glint accent; also usable as a UI-style world sparkle.

*Frames: 0.06 / 0.3 / 0.9 s. 13 layers, 65 particles per play, about 1.7 s long.*

### VFX_092
![VFX_092](visuals/effects/VFX_092.jpg)

Ground skid wall: white ink spike arches and a crashing white wave rising over black and white speed lines along the ground, with shards. A slide-stop, skid or ground-rush impact (it plays directionally).

*Frames: 0.06 / 0.3 / 0.9 s. 10 layers, 44 particles per play, about 1.2 s long.*

### VFX_093
![VFX_093](visuals/effects/VFX_093.jpg)

Soft ground wind crater (twin of 070): a pale spiral impact spot with wind slashes, then translucent wind clouds that dissolve.

*Frames: 0.06 / 0.3 / 0.9 s. 20 layers, 106 particles per play, about 3.0 s long.*

### VFX_094
![VFX_094](visuals/effects/VFX_094.jpg)

Lightning crash: a white flash over black spider-crack ink on the ground, then a huge white electric explosion of jagged lightning bolts, sparks and a ring. A thunder strike or lightning ult; it spans about 75 studs, so the frames overlap.

*Frames: 0.06 / 0.3 / 0.9 s. 23 layers, 102 particles per play, about 2.6 s long.*

### VFX_095
![VFX_095](visuals/effects/VFX_095.jpg)

Soft white flash: a fuzzy white starburst ball, then a faint glow ring. A gentle heal, block or ping flash; low-key.

*Frames: 0.06 / 0.3 / 0.9 s. 20 layers, 198 particles per play, about 1.2 s long.*

### VFX_096
![VFX_096](visuals/effects/VFX_096.jpg)

Twin of 073 (big earth slam): a white god-ray burst, a spinning smoke disc with rocks, then a dirty lingering smoke cloud.

*Frames: 0.06 / 0.3 / 0.9 s. 58 layers, 450 particles per play, about 4.4 s long.*
