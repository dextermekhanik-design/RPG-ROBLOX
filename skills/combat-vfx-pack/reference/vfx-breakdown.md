# Combat VFX Pack breakdown

A layer-by-layer study of all 96 effects in `assets/CombatVFXPack.rbxm`, produced by `tools/breakdown.py` from the emitter settings. Roles (flash, shockwave, sparks, smoke...) are inferred from lifetime, speed, size curve, orientation and LightEmission, so treat them as a strong guess and confirm by previewing in Studio. The texture images themselves were not viewed.

## 1. How this pack builds an effect

- **Every effect is a stack of layers, not one emitter.** Median 15.5 layers per effect (range 2 to 121).
- **Nearly everything is a burst.** 2061 of 2073 emitters carry `EmitCount`; only 45 are left Enabled (auras). Median EmitCount is 2.5: a handful of big, well-shaped particles rather than hundreds of small ones.
- **Timing comes from lifetimes, not delays.** Only 58 of 2073 emitters have an EmitDelay above 0, and 87 of 96 effects fire every layer on the same frame. The phases come from layering lifetimes: flashes die within ~0.1 s, shockwaves and sparks within ~0.3-0.7 s, smoke and debris linger ~1 s. Size and Transparency curves shape each layer inside its lifetime. The release, impact and linger phases are there; **there is no anticipation/wind-up layer in any effect**, so charge-ups have to be built separately.
- **The tiny-speed trick.** 711 emitters have a Speed below 0.01 studs/s. The particle effectively stays put, but it still has a direction, so VelocityPerpendicular/Parallel orientation works. That's how flat rings and crescents get pointed in the emission direction.
- **Held emitters.** 218 emitters use EmitDuration, staying on for a set time (often 1-2 s) for sustained sparks, smoke or auras.
- **Flipbooks carry the detail.** 985 emitters (48%) use flipbook sheets, mostly 4x4 in OneShot mode: animated smoke, fire and impact sprites instead of static images.
- **Orientation is used deliberately.** VelocityPerpendicular 951, VelocityParallel 557, FacingCamera 541. Perpendicular sprites lie flat to their direction: ground rings, crescents and shockwave discs. Parallel sprites stretch along their flight: sparks and speed streaks.
- **Dark layers with negative LightEmission.** 389 emitters use LightEmission below 0 (-1 to -5). Negative LightEmission darkens what is behind the particle, which gives the black ink, shadow and contrast layer under bright cores (the 'dark base' in your roblox-vfx-sfx quality bar).
- **Stretch for speed.** 514 emitters use Squash to turn round sprites into streaks.
- **Drag stops bursts sharply.** 861 emitters have Drag above 0: particles shoot out fast and stop, the snappy anime look.
- **LockedToPart** on 744 emitters, so those layers ride with the attachment (useful when the template is welded to a moving character).
- **Slow-motion layers.** 503 emitters tween `TimeScale` (TimeScale_Start/End/Duration attributes) for a slowed hit-stop feel.
- **Recolour hooks.** 124 emitters are marked Recolor/Colorable, so those effects are meant to be tinted per character.

## 2. Layer recipes (pack medians per role)

Use these as starting values when building your own layer of the same kind.

| Role | Emitters | Lifetime (s) | Speed | Max size | EmitCount | LightEmission | Starts at (s) | Usual orientation | Flipbook % | Locked % |
|---|---|---|---|---|---|---|---|---|---|---|
| flat sprite (ring / crescent / shockwave) | 469 | 0.7 | 0.007 | 14.62 | 2.0 | 0.2 | 0 | VelocityPerpendicular | 43 | 30 |
| dark layer | 389 | 0.3 | 42.039 | 6.15 | 3.0 | -2.0 | 0 | VelocityParallel | 66 | 35 |
| flash | 330 | 0.1 | 0.003 | 9.43 | 2.0 | 1.0 | 0.0 | VelocityPerpendicular | 28 | 52 |
| fast particles | 186 | 1.0 | 80.0 | 7.555 | 5.0 | 0.4 | 0.0 | FacingCamera | 58 | 16 |
| streaks / sparks | 167 | 0.3 | 107.37 | 6.92 | 4.0 | 0.1 | 0 | VelocityParallel | 44 | 31 |
| misc sprite | 144 | 0.35 | 10.005 | 6.38 | 3.0 | 0.0 | 0.0 | VelocityPerpendicular | 51 | 44 |
| smoke / dust | 136 | 1.0 | 15.759 | 5.195 | 4.0 | 0.0 | 0.0 | VelocityParallel | 60 | 32 |
| glow / core sprite | 126 | 0.324 | 0.003 | 7.26 | 2.0 | 1.0 | 0.0 | FacingCamera | 33 | 52 |
| debris | 55 | 0.9 | 49.917 | 1.0 | 13.0 | 0.0 | 0 | FacingCamera | 58 | 35 |
| shockwave / burst sprite | 44 | 0.302 | 0.004 | 22.65 | 1.0 | 0.3 | 0.0 | FacingCamera | 41 | 32 |
| embers | 25 | 0.89 | 15.0 | 1.0 | 8.0 | 1.0 | 0 | VelocityParallel | 32 | 28 |
| aura (looping) | 2 | 0.4 | 27.5 | 1.69 | 30.0 | 1.0 | 0.0 | VelocityParallel | 0 | 100 |

Other layer types: beam / slash arc 27, highlight 2, light 1.

## 3. Effects by kind

- **medium impact** (40): VFX_004, VFX_006, VFX_007, VFX_016, VFX_017, VFX_018, VFX_021, VFX_022, VFX_023, VFX_028, VFX_029, VFX_030, VFX_033, VFX_035, VFX_036, VFX_037, VFX_039, VFX_040, VFX_041, VFX_042, VFX_043, VFX_047, VFX_048, VFX_050, VFX_054, VFX_057, VFX_058, VFX_059, VFX_061, VFX_062, VFX_064, VFX_065, VFX_066, VFX_067, VFX_068, VFX_078, VFX_082, VFX_084, VFX_092, VFX_095
- **heavy impact / ult** (35): VFX_001, VFX_002, VFX_003, VFX_005, VFX_008, VFX_011, VFX_012, VFX_013, VFX_014, VFX_015, VFX_019, VFX_020, VFX_038, VFX_045, VFX_046, VFX_051, VFX_056, VFX_060, VFX_063, VFX_070, VFX_071, VFX_072, VFX_073, VFX_079, VFX_080, VFX_081, VFX_083, VFX_085, VFX_086, VFX_087, VFX_088, VFX_089, VFX_093, VFX_094, VFX_096
- **light hit** (14): VFX_009, VFX_010, VFX_024, VFX_025, VFX_026, VFX_027, VFX_031, VFX_032, VFX_052, VFX_053, VFX_055, VFX_069, VFX_077, VFX_090
- **aura / looping** (6): VFX_034, VFX_049, VFX_074, VFX_075, VFX_076, VFX_091
- **slash / beam** (1): VFX_044

## 4. Texture library

748 unique textures. The most reused ones, with the role they mostly play, are the pack's core sprite kit. Reuse them for your own effects. Open an ID in the Toolbox or Asset Manager to see the image.

| Texture | Uses | Main role |
|---|---|---|
| `rbxassetid://76457005038833` | 22 | dark layer |
| `rbxassetid://10176632695` | 17 | glow / core sprite |
| `rbxassetid://13350500478` | 17 | flash |
| `rbxassetid://15028417355` | 16 | flash |
| `rbxassetid://15269685466` | 16 | flat sprite (ring / crescent / shockwave) |
| `rbxassetid://13417315210` | 15 | flat sprite (ring / crescent / shockwave) |
| `rbxassetid://13943284807` | 15 | dark layer |
| `rbxassetid://9710916533` | 14 | flash |
| `rbxassetid://14277915348` | 14 | flash |
| `rbxassetid://13805841956` | 14 | dark layer |
| `rbxassetid://14683477626` | 13 | fast particles |
| `rbxassetid://18118762332` | 13 | flash |
| `rbxassetid://73781423701221` | 13 | dark layer |
| `rbxassetid://124446745740915` | 12 | misc sprite |
| `rbxassetid://78217717322704` | 12 | smoke / dust |
| `rbxassetid://14367067724` | 12 | flash |
| `rbxassetid://12356382511` | 12 | flat sprite (ring / crescent / shockwave) |
| `rbxassetid://11448304274` | 12 | dark layer |
| `rbxassetid://138000070660679` | 12 | streaks / sparks |
| `rbxassetid://79696728389259` | 12 | streaks / sparks |
| `rbxassetid://13547068200` | 12 | dark layer |
| `rbxassetid://7016382152` | 11 | dark layer |
| `rbxassetid://124496681233800` | 10 | dark layer |
| `rbxassetid://87819339804153` | 10 | dark layer |
| `rbxassetid://16070964921` | 10 | debris |
| `rbxassetid://15413764911` | 10 | dark layer |
| `rbxassetid://15134750202` | 10 | flash |
| `rbxassetid://6967099425` | 10 | dark layer |
| `rbxassetid://9563725311` | 10 | misc sprite |
| `rbxassetid://132462744152797` | 9 | flat sprite (ring / crescent / shockwave) |
| `rbxassetid://15347950119` | 9 | dark layer |
| `rbxassetid://92217337435833` | 9 | dark layer |
| `rbxassetid://13734332372` | 9 | dark layer |
| `rbxassetid://8048608283` | 9 | flat sprite (ring / crescent / shockwave) |
| `rbxassetid://10439119562` | 9 | streaks / sparks |
| `rbxassetid://124283109946757` | 9 | dark layer |
| `rbxassetid://13712007292` | 9 | fast particles |
| `rbxassetid://132258859821606` | 8 | flat sprite (ring / crescent / shockwave) |
| `rbxassetid://15343221274` | 8 | smoke / dust |
| `rbxassetid://18348331508` | 8 | smoke / dust |

## 5. Families (same effect, different version)

38 effects belong to 15 families that use exactly the same textures, so the pack holds about 73 distinct designs. Inside a family the layers match; what changes is the colour, or (when the colours match too) size, rotation or speed. Use a family as one move with colour or strength variants.

- VFX_001 (white), VFX_060 (white)
- VFX_009 (red), VFX_010 (red) - layer counts differ slightly
- VFX_011 (yellow), VFX_012 (white), VFX_013 (red)
- VFX_014 (white), VFX_015 (white) - layer counts differ slightly
- VFX_017 (red/orange), VFX_021 (red/orange)
- VFX_019 (white), VFX_020 (white)
- VFX_024 (white), VFX_025 (orange)
- VFX_028 (red), VFX_029 (red), VFX_030 (orange)
- VFX_035 (red), VFX_036 (orange), VFX_037 (blue)
- VFX_052 (white), VFX_053 (red)
- VFX_057 (white), VFX_058 (white), VFX_059 (white), VFX_061 (white), VFX_062 (white) - layer counts differ slightly
- VFX_064 (white), VFX_065 (white), VFX_066 (white), VFX_067 (white) - layer counts differ slightly
- VFX_070 (white), VFX_093 (white)
- VFX_073 (white), VFX_096 (white)
- VFX_079 (red/orange), VFX_081 (red/orange)

## 6. Effect by effect

Many layers list only white/black/gray: their colour comes from the texture image itself, with the ColorSequence left white. Those effects are tinted by the texture, and only recolourable ones should be recoloured in code.

Each line is a layer group: how many emitters play that role, how long they are visible, their colours, and notable settings. Windows are start to end of the longest particle (seconds). Sorted by when they finish, so it reads as release > impact > linger.

### VFX_006: medium impact, gray
7 layers, 15 particles, 2.62 s total, 1 beats; 3 flipbook, 2 dark, 7 slow-mo layers.

- **dark layer** x2: 0.00-0.80 s, 4 particles, gray (flipbook 4x4, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x2: 0.00-2.52 s, 2 particles, black/white (slow-mo)
- **misc sprite** x2: 0.00-2.52 s, 7 particles, gray (flipbook 4x4, slow-mo)
- **smoke / dust** x1: 0.00-2.62 s, 2 particles, gray (slow-mo)

### VFX_085: heavy impact / ult, white
43 layers, 82 particles, 2.42 s total, 1 beats; 30 flipbook, 12 dark, 2 recolourable layers.

- **misc sprite** x1: 0.00-0.17 s, 1 particles, white
- **flash** x13: 0.00-2.12 s, 21 particles, white (flipbook 4x4/2x2, squash, held)
- **dark layer** x12: 0.00-2.20 s, 13 particles, white (flipbook 4x4/8x8, squash, held)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-2.25 s, 1 particles, white (flipbook 4x4, held)
- **streaks / sparks** x8: 0.00-2.29 s, 26 particles, white (flipbook 4x4, squash, held)
- **shockwave / burst sprite** x2: 0.00-2.30 s, 1 particles, white (flipbook 4x4, held)
- **fast particles** x5: 0.00-2.40 s, 17 particles, white (flipbook 4x4/8x8, held)
- **debris** x1: 0.00-2.42 s, 2 particles, white (flipbook 4x4, held)

### VFX_004: medium impact, gray
6 layers, 14 particles, 2.62 s total, 1 beats; 3 flipbook, 2 dark, 6 slow-mo layers.

- **dark layer** x2: 0.00-0.80 s, 4 particles, gray (flipbook 4x4, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-2.52 s, 2 particles, gray (flipbook 4x4, slow-mo)
- **misc sprite** x1: 0.00-2.52 s, 5 particles, gray (slow-mo)
- **smoke / dust** x2: 0.00-2.62 s, 3 particles, black/gray (slow-mo)

### VFX_082: medium impact, white
14 layers, 73 particles, 0.6 s total, 1 beats; 11 flipbook layers.

- **flash** x4: 0.00-0.07 s, 14 particles, white (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x5: 0.00-0.40 s, 17 particles, white (flipbook 4x4)
- **smoke / dust** x5: 0.00-0.60 s, 42 particles, white (flipbook 4x4, squash)

### VFX_087: heavy impact / ult, white
60 layers, 350 particles, 2.75 s total, 1 beats; 39 flipbook, 3 dark layers.

- **flash** x3: 0.00-0.11 s, 4 particles, white (flipbook 2x2, squash)
- **shockwave / burst sprite** x1: 0.00-0.30 s, 1 particles, white (flipbook 4x4)
- **misc sprite** x2: 0.00-0.49 s, 2 particles, white (squash)
- **smoke / dust** x4: 0.00-1.50 s, 15 particles, white (flipbook 4x4, squash)
- **streaks / sparks** x14: 0.00-1.50 s, 77 particles, white (flipbook 4x4/8x8, squash)
- **dark layer** x3: 0.00-1.55 s, 13 particles, white (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x10: 0.00-2.02 s, 24 particles, white (flipbook 4x4)
- **fast particles** x23: 0.00-2.75 s, 214 particles, white (flipbook 4x4/8x8/2x2)

### VFX_044: slash / beam, orange, yellow
45 layers, 147 particles, 0.76 s total, 1 beats; 7 flipbook, 11 dark layers.

- **flash** x1: 0.00-0.11 s, 1 particles, gray
- **beam / slash arc** x11: 0.00-0.20 s, gray/white (held)
- **dark layer** x11: 0.00-0.23 s, 44 particles, black/gray/orange/white/yellow (flipbook 4x4, squash)
- **streaks / sparks** x6: 0.00-0.24 s, 64 particles, gray/white (flipbook 4x4, squash)
- **glow / core sprite** x2: 0.00-0.50 s, 3 particles, black/white (squash)
- **embers** x1: 0.00-0.70 s, 2 particles, white
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-0.70 s, 12 particles, black/gray/white
- **misc sprite** x7: 0.00-0.76 s, 21 particles, black/white (flipbook 4x4, squash)

### VFX_001: heavy impact / ult, white
48 layers, 422 particles, 4.4 s total, 1 beats; 17 flipbook, 1 dark, 6 recolourable layers.

- **flash** x12: 0.00-0.12 s, 39 particles, white (squash)
- **dark layer** x1: 0.00-0.13 s, 14 particles, white (squash)
- **shockwave / burst sprite** x2: 0.00-0.40 s, 4 particles, white
- **glow / core sprite** x2: 0.00-0.89 s, 4 particles, white
- **flat sprite (ring / crescent / shockwave)** x10: 0.00-1.38 s, 35 particles, white (flipbook 4x4)
- **smoke / dust** x2: 0.00-1.48 s, 15 particles, white (flipbook 4x4, squash)
- **streaks / sparks** x6: 0.00-1.50 s, 118 particles, white (flipbook 8x8, squash)
- **misc sprite** x2: 0.00-3.00 s, 11 particles, white (flipbook 4x4)
- **debris** x2: 0.00-3.55 s, 32 particles, white (flipbook 2x2)
- **fast particles** x9: 0.00-4.40 s, 150 particles, white (flipbook 4x4/8x8)

### VFX_071: heavy impact / ult, white
27 layers, 135 particles, 2.43 s total, 2 beats; 17 flipbook, 6 dark layers.

- **glow / core sprite** x1: 0.00-0.18 s, 3 particles, white
- **misc sprite** x1: 0.00-0.20 s, 1 particles, white
- **flash** x2: 0.00-0.22 s, 5 particles, white (flipbook 2x2, held)
- **flat sprite (ring / crescent / shockwave)** x9: 0.00-0.68 s, 21 particles, white (flipbook 4x4, held)
- **smoke / dust** x2: 0.00-0.80 s, 20 particles, white (flipbook 4x4, squash)
- **dark layer** x6: 0.00-1.16 s, 38 particles, white (flipbook 4x4, squash)
- **fast particles** x4: 0.00-1.85 s, 35 particles, white (flipbook 4x4)
- **streaks / sparks** x2: 0.00-2.43 s, 12 particles, white (flipbook 4x4, squash, held)

### VFX_092: medium impact, white
10 layers, 44 particles, 1.2 s total, 1 beats; 10 flipbook, 4 dark layers.

- **dark layer** x4: 0.00-0.90 s, 13 particles, white (flipbook 4x4, squash)
- **misc sprite** x2: 0.00-1.00 s, 4 particles, white (flipbook 4x4)
- **fast particles** x2: 0.00-1.20 s, 12 particles, white (flipbook 4x4/8x8)
- **streaks / sparks** x2: 0.00-1.20 s, 15 particles, white (flipbook 8x8, squash)

### VFX_068: medium impact, red
19 layers, 149 particles, 2.0 s total, 1 beats; 9 flipbook, 19 slow-mo layers.

- **flash** x2: 0.00-0.07 s, 2 particles, black/gray (slow-mo)
- **misc sprite** x1: 0.00-0.43 s, 11 particles, red (slow-mo)
- **smoke / dust** x5: 0.00-1.95 s, 48 particles, black/red (flipbook 8x8/4x4, squash, slow-mo)
- **debris** x8: 0.00-1.98 s, 66 particles, red (flipbook 4x4/8x8, squash, slow-mo)
- **embers** x3: 0.00-2.00 s, 22 particles, red (slow-mo)

### VFX_063: heavy impact / ult, gray
22 layers, 63 particles, 3.48 s total, 1 beats; 8 flipbook, 2 dark, 14 slow-mo, 2 recolourable layers.

- **flash** x2: 0.00-0.14 s, 2 particles, gray (flipbook 4x4, slow-mo)
- **shockwave / burst sprite** x1: 0.00-0.17 s, 1 particles, white (flipbook 4x4, slow-mo)
- **dark layer** x2: 0.00-0.25 s, 2 particles, gray (flipbook 4x4, slow-mo)
- **glow / core sprite** x2: 0.00-0.30 s, 4 particles, gray/white (flipbook 4x4)
- **misc sprite** x6: 0.00-0.97 s, 7 particles, gray/white (flipbook 4x4/2x2/8x8, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-1.20 s, 27 particles, gray/white (slow-mo)
- **smoke / dust** x3: 0.00-3.48 s, 20 particles, gray (squash, slow-mo)

### VFX_057: medium impact, white
6 layers, 28 particles, 1.2 s total, 1 beats; 2 flipbook, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 4x4/8x8)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_072: heavy impact / ult, white
75 layers, 436 particles, 2.58 s total, 1 beats; 32 flipbook, 23 dark layers.

- **flash** x25: 0.00-0.12 s, 45 particles, white (flipbook 2x2/4x4, squash)
- **shockwave / burst sprite** x1: 0.00-0.20 s, 5 particles, white
- **fast particles** x8: 0.00-0.60 s, 74 particles, white (flipbook 4x4)
- **streaks / sparks** x7: 0.00-0.60 s, 90 particles, white (flipbook 4x4, squash)
- **dark layer** x23: 0.00-1.50 s, 186 particles, white (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x11: 0.00-2.58 s, 36 particles, white (flipbook 4x4)

### VFX_051: heavy impact / ult, white
51 layers, 176 particles, 3.54 s total, 5 beats; 22 flipbook, 17 dark layers.

- **misc sprite** x1: 0.00-0.23 s, 3 particles, white
- **flash** x6: 0.00-0.47 s, 15 particles, white (held)
- **shockwave / burst sprite** x1: 0.00-0.50 s, 1 particles, white
- **dark layer** x17: 0.00-1.03 s, 59 particles, white (flipbook 8x8/2x2/4x4, squash, held)
- **streaks / sparks** x1: 0.00-1.20 s, 7 particles, white (flipbook 4x4, squash)
- **smoke / dust** x6: 0.00-2.00 s, 11 particles, white (squash, held)
- **debris** x4: 0.00-2.43 s, 33 particles, white (flipbook 2x2)
- **fast particles** x6: 0.00-3.50 s, 22 particles, white (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x9: 0.00-3.54 s, 25 particles, white (flipbook 4x4)

### VFX_009: light hit, red
5 layers, 5 particles, 0.79 s total, 1 beats; 1 flipbook, 2 dark layers.

- **flash** x1: 0.00-0.31 s, 1 particles, red (held)
- **dark layer** x2: 0.00-0.44 s, 2 particles, red (squash, held)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-0.76 s, 1 particles, white (held)
- **debris** x1: 0.00-0.79 s, 1 particles, red (flipbook 2x2, held)

### VFX_019: heavy impact / ult, white
52 layers, 105 particles, 1.05 s total, 1 beats; 17 flipbook, 11 dark, 52 slow-mo layers.

- **flat sprite (ring / crescent / shockwave)** x1: 0.00-0.15 s, 2 particles, black/white (flipbook 4x4, slow-mo)
- **flash** x11: 0.00-0.16 s, 24 particles, black/white (squash, slow-mo, held)
- **misc sprite** x3: 0.00-0.20 s, 3 particles, black/white (flipbook 4x4, squash, slow-mo)
- **shockwave / burst sprite** x2: 0.00-0.29 s, 4 particles, black/white (flipbook 4x4, slow-mo, held)
- **fast particles** x3: 0.00-0.31 s, 9 particles, black/white (slow-mo, held)
- **streaks / sparks** x18: 0.00-0.50 s, 18 particles, black/white (flipbook 4x4/8x8, squash, slow-mo, held)
- **smoke / dust** x3: 0.00-0.71 s, 3 particles, black/white (flipbook 8x8, squash, slow-mo, held)
- **dark layer** x11: 0.00-1.05 s, 42 particles, black/white (squash, slow-mo, held)

### VFX_008: heavy impact / ult, white
15 layers, 27 particles, 2.62 s total, 1 beats; 8 flipbook, 6 dark, 15 slow-mo layers.

- **flash** x1: 0.00-0.05 s, 2 particles, white (squash, slow-mo)
- **shockwave / burst sprite** x1: 0.00-0.50 s, 2 particles, white (flipbook 4x4, slow-mo)
- **dark layer** x6: 0.00-0.80 s, 10 particles, gray/white (flipbook 4x4, slow-mo)
- **glow / core sprite** x1: 0.00-1.00 s, 1 particles, black (slow-mo)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-2.52 s, 4 particles, black/gray/white (flipbook 4x4, slow-mo)
- **misc sprite** x1: 0.00-2.52 s, 5 particles, gray (slow-mo)
- **smoke / dust** x2: 0.00-2.62 s, 3 particles, gray/white (slow-mo)

### VFX_029: medium impact, red
13 layers, 24 particles, 0.5 s total, 1 beats; 2 flipbook layers.

- **flash** x4: 0.00-0.10 s, 7 particles, red (flipbook 4x4)
- **shockwave / burst sprite** x1: 0.00-0.20 s, 1 particles, white
- **glow / core sprite** x5: 0.00-0.25 s, 10 particles, red (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.50 s, 6 particles, red

### VFX_003: heavy impact / ult, white
30 layers, 92 particles, 2.62 s total, 1 beats; 17 flipbook, 15 dark, 30 slow-mo layers.

- **flash** x2: 0.00-0.05 s, 3 particles, black/white (squash, slow-mo)
- **shockwave / burst sprite** x1: 0.00-0.50 s, 2 particles, black/white (flipbook 4x4, slow-mo)
- **streaks / sparks** x1: 0.00-1.00 s, 2 particles, black/white (flipbook 4x4, slow-mo)
- **dark layer** x15: 0.00-1.50 s, 62 particles, black/white (flipbook 4x4/2x2, squash, slow-mo)
- **glow / core sprite** x2: 0.00-2.00 s, 2 particles, black/white (slow-mo)
- **flat sprite (ring / crescent / shockwave)** x4: 0.00-2.52 s, 9 particles, black/white (slow-mo)
- **misc sprite** x2: 0.00-2.52 s, 7 particles, black/white (flipbook 4x4, slow-mo)
- **smoke / dust** x3: 0.00-2.62 s, 5 particles, black/white (flipbook 4x4, slow-mo)

### VFX_002: heavy impact / ult, white
118 layers, 258 particles, 3.34 s total, 1 beats; 58 flipbook, 6 dark, 4 slow-mo layers.

- **highlight** x2: 0.00-0.00 s
- **flash** x10: 0.00-0.14 s, 13 particles, white (flipbook 4x4)
- **shockwave / burst sprite** x4: 0.00-0.50 s, 3 particles, white (flipbook 4x4, squash, slow-mo)
- **debris** x1: 0.00-0.80 s, 8 particles, white
- **streaks / sparks** x10: 0.00-1.21 s, 61 particles, white (flipbook 8x8/4x4, squash, slow-mo)
- **glow / core sprite** x10: 0.00-1.43 s, 17 particles, white (flipbook 4x4, squash)
- **misc sprite** x2: 0.00-1.50 s, 3 particles, white (flipbook 4x4, squash)
- **dark layer** x6: 0.00-1.67 s, 16 particles, white (flipbook 4x4, squash, slow-mo)
- **embers** x6: 0.00-1.69 s, 6 particles, white (flipbook 4x4)
- **fast particles** x14: 0.00-2.23 s, 43 particles, white (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x42: 0.00-2.51 s, 67 particles, white (flipbook 4x4)
- **smoke / dust** x11: 0.00-3.34 s, 20 particles, white (flipbook 4x4, squash)

### VFX_038: heavy impact / ult, orange, red
25 layers, 476 particles, 4.2 s total, 2 beats; 10 flipbook, 2 dark layers.

- **flash** x5: 0.10-0.44 s, 19 particles, gray (flipbook 4x4, held)
- **fast particles** x2: 0.10-0.73 s, 50 particles, black/white (flipbook 4x4)
- **misc sprite** x3: 0.00-0.80 s, 100 particles, black/gray/orange (flipbook 4x4, squash)
- **streaks / sparks** x4: 0.00-1.10 s, 156 particles, orange/red (squash, held)
- **dark layer** x2: 0.00-1.20 s, 44 particles, orange/white (flipbook 4x4, squash, held)
- **debris** x1: 0.00-1.30 s, 55 particles, gray (flipbook 4x4, held)
- **embers** x2: 0.00-1.70 s, 24 particles, orange/red (squash, held)
- **smoke / dust** x2: 0.10-1.80 s, 24 particles, black/orange/red (held)
- **flat sprite (ring / crescent / shockwave)** x4: 0.10-4.20 s, 4 particles, black (flipbook 4x4, held)

### VFX_042: medium impact, red
9 layers, 33 particles, 0.69 s total, 1 beats; 7 flipbook, 3 dark, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 8x8/4x4)
- **dark layer** x3: 0.00-0.20 s, 3 particles, red (flipbook 4x4)
- **glow / core sprite** x2: 0.00-0.40 s, 12 particles, red (flipbook 4x4)
- **misc sprite** x1: 0.00-0.40 s, 8 particles, red
- **smoke / dust** x1: 0.00-0.69 s, 6 particles, black/red (flipbook 4x4)

### VFX_013: heavy impact / ult, red
28 layers, 109 particles, 2.62 s total, 1 beats; 18 flipbook, 16 dark, 26 slow-mo layers.

- **flash** x2: 0.00-0.05 s, 3 particles, black/red (squash, slow-mo)
- **glow / core sprite** x1: 0.00-1.20 s, 2 particles, black/red
- **smoke / dust** x3: 0.00-1.45 s, 6 particles, black/red (flipbook 4x4, slow-mo)
- **dark layer** x16: 0.00-1.50 s, 81 particles, black/red (flipbook 4x4/8x8, squash, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-2.62 s, 17 particles, black/red (flipbook 4x4, slow-mo)

### VFX_052: light hit, white
2 layers, 2 particles, 0.24 s total, 1 beats; 2 dark layers.

- **dark layer** x2: 0.00-0.24 s, 2 particles, white (squash)

### VFX_078: medium impact, purple
9 layers, 50 particles, 0.5 s total, 1 beats; 9 flipbook layers.

- **flash** x1: 0.00-0.07 s, 1 particles, purple (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x5: 0.00-0.40 s, 17 particles, purple (flipbook 4x4)
- **smoke / dust** x3: 0.00-0.50 s, 32 particles, purple (flipbook 4x4, squash)

### VFX_074: aura / looping, white
29 layers, 70 particles, 2.43 s total, 1 beats; 11 flipbook, 12 looping layers.

- **beam / slash arc** x16: 0.00-0.00 s, white
- **fast particles** x9: 0.00-1.00 s, 37 particles, white (flipbook 4x4/8x8, looping)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-1.71 s, 11 particles, white (looping)
- **smoke / dust** x3: 0.00-2.43 s, 22 particles, white (flipbook 4x4, looping, held)

### VFX_028: medium impact, red
13 layers, 24 particles, 0.5 s total, 1 beats; 2 flipbook layers.

- **flash** x4: 0.00-0.10 s, 7 particles, red (flipbook 4x4)
- **shockwave / burst sprite** x1: 0.00-0.20 s, 1 particles, red
- **glow / core sprite** x5: 0.00-0.25 s, 10 particles, red (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.50 s, 6 particles, red

### VFX_020: heavy impact / ult, white
52 layers, 105 particles, 1.05 s total, 1 beats; 17 flipbook, 11 dark, 52 slow-mo layers.

- **flat sprite (ring / crescent / shockwave)** x1: 0.00-0.15 s, 2 particles, black/white (flipbook 4x4, slow-mo)
- **flash** x11: 0.00-0.16 s, 24 particles, black/white (squash, slow-mo, held)
- **misc sprite** x3: 0.00-0.20 s, 3 particles, black/white (flipbook 4x4, squash, slow-mo)
- **shockwave / burst sprite** x2: 0.00-0.29 s, 4 particles, black/white (flipbook 4x4, slow-mo, held)
- **fast particles** x3: 0.00-0.31 s, 9 particles, black/white (slow-mo, held)
- **streaks / sparks** x18: 0.00-0.50 s, 18 particles, black/white (flipbook 8x8/4x4, squash, slow-mo, held)
- **smoke / dust** x3: 0.00-0.71 s, 3 particles, black/white (flipbook 8x8, squash, slow-mo, held)
- **dark layer** x11: 0.00-1.05 s, 42 particles, black/white (squash, slow-mo, held)

### VFX_080: heavy impact / ult, red, orange
18 layers, 96 particles, 3.0 s total, 1 beats; 8 flipbook, 1 looping layers.

- **flash** x5: 0.00-0.10 s, 19 particles, orange/red (flipbook 4x4)
- **streaks / sparks** x1: 0.00-0.10 s, 1 particles, orange/red (squash)
- **shockwave / burst sprite** x1: 0.00-0.20 s, 5 particles, red/white (flipbook 4x4)
- **glow / core sprite** x1: 0.00-0.41 s, 1 particles, orange (flipbook 4x4)
- **embers** x1: 0.00-0.75 s, 35 particles, red (flipbook 2x2, squash)
- **flat sprite (ring / crescent / shockwave)** x7: 0.00-2.81 s, 29 particles, red/white (flipbook 4x4)
- **misc sprite** x2: 0.00-3.00 s, 6 particles, red/white (flipbook 4x4, looping)

### VFX_012: heavy impact / ult, white
28 layers, 109 particles, 2.62 s total, 1 beats; 18 flipbook, 16 dark, 26 slow-mo layers.

- **flash** x2: 0.00-0.05 s, 3 particles, black/white (squash, slow-mo)
- **glow / core sprite** x1: 0.00-1.20 s, 2 particles, black/white
- **smoke / dust** x3: 0.00-1.45 s, 6 particles, black/white (flipbook 4x4, slow-mo)
- **dark layer** x16: 0.00-1.50 s, 81 particles, black/white (flipbook 4x4/8x8, squash, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-2.62 s, 17 particles, black/white (flipbook 4x4, slow-mo)

### VFX_039: medium impact, red
14 layers, 71 particles, 0.8 s total, 1 beats; 10 flipbook, 3 dark, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 8x8/4x4)
- **dark layer** x3: 0.00-0.20 s, 3 particles, red (flipbook 4x4)
- **glow / core sprite** x3: 0.00-0.40 s, 13 particles, red/white (flipbook 4x4)
- **misc sprite** x2: 0.00-0.40 s, 14 particles, black/red (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x4: 0.00-0.80 s, 37 particles, red/white (flipbook 4x4/2x2)

### VFX_034: aura / looping, white
3 layers, 45 particles, 0.05 s total, 1 beats; 3 looping layers.

- **flash** x3: 0.00-0.05 s, 45 particles, black/white (squash, looping)

### VFX_011: heavy impact / ult, yellow
28 layers, 109 particles, 2.62 s total, 1 beats; 18 flipbook, 16 dark, 26 slow-mo layers.

- **flash** x2: 0.00-0.05 s, 3 particles, white/yellow (squash, slow-mo)
- **glow / core sprite** x1: 0.00-1.20 s, 2 particles, white/yellow
- **smoke / dust** x3: 0.00-1.45 s, 6 particles, white/yellow (flipbook 4x4, slow-mo)
- **dark layer** x16: 0.00-1.50 s, 81 particles, white/yellow (flipbook 4x4/8x8, squash, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-2.62 s, 17 particles, white/yellow (flipbook 4x4, slow-mo)

### VFX_083: heavy impact / ult, white
19 layers, 135 particles, 2.96 s total, 1 beats; 11 flipbook, 1 dark, 19 slow-mo layers.

- **dark layer** x1: 0.00-0.12 s, 26 particles, white (flipbook 2x2, slow-mo)
- **flash** x1: 0.00-0.13 s, 3 particles, white (flipbook 4x4, slow-mo)
- **debris** x4: 0.00-1.00 s, 17 particles, white (flipbook 4x4, squash, slow-mo)
- **fast particles** x1: 0.00-1.00 s, 7 particles, white (flipbook 4x4, slow-mo)
- **streaks / sparks** x1: 0.00-1.56 s, 23 particles, white (squash, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x8: 0.00-1.91 s, 23 particles, white (flipbook 4x4, slow-mo)
- **misc sprite** x3: 0.00-2.96 s, 36 particles, white (flipbook 4x4, squash, slow-mo)

### VFX_095: medium impact, white
20 layers, 198 particles, 1.2 s total, 1 beats; 3 flipbook, 2 looping layers.

- **flash** x4: 0.00-0.14 s, 20 particles, white
- **misc sprite** x3: 0.00-0.25 s, 27 particles, white (flipbook 2x2, squash)
- **streaks / sparks** x1: 0.00-0.25 s, 20 particles, white (squash)
- **aura (looping)** x2: 0.00-0.55 s, 60 particles, white (looping)
- **smoke / dust** x1: 0.00-0.55 s, 5 particles, white
- **glow / core sprite** x5: 0.00-0.65 s, 50 particles, white (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x4: 0.00-1.20 s, 16 particles, white (flipbook 4x4)

### VFX_048: medium impact, gray
10 layers, 26 particles, 1.2 s total, 1 beats.

- **fast particles** x3: 0.00-1.20 s, 8 particles, gray/white (held)
- **flat sprite (ring / crescent / shockwave)** x7: 0.00-1.20 s, 18 particles, gray/white (held)

### VFX_016: medium impact, red
10 layers, 24 particles, 2.62 s total, 1 beats; 5 flipbook, 4 dark, 10 slow-mo layers.

- **dark layer** x4: 0.00-0.80 s, 12 particles, gray/red (flipbook 4x4, squash, slow-mo)
- **glow / core sprite** x1: 0.00-1.00 s, 1 particles, black (slow-mo)
- **flat sprite (ring / crescent / shockwave)** x2: 0.00-2.52 s, 2 particles, black/white (slow-mo)
- **misc sprite** x2: 0.00-2.52 s, 7 particles, gray (flipbook 4x4, slow-mo)
- **smoke / dust** x1: 0.00-2.62 s, 2 particles, gray (slow-mo)

### VFX_014: heavy impact / ult, white
54 layers, 284 particles, 1.8 s total, 1 beats; 30 flipbook, 28 dark, 36 slow-mo layers.

- **flash** x8: 0.00-0.10 s, 8 particles, black/white (squash, slow-mo)
- **glow / core sprite** x2: 0.00-0.20 s, 2 particles, black/white (squash, slow-mo)
- **shockwave / burst sprite** x2: 0.00-0.20 s, 2 particles, black/white (slow-mo)
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-0.80 s, 14 particles, black/white (flipbook 4x4, slow-mo)
- **fast particles** x8: 0.00-1.00 s, 50 particles, black/white (flipbook 8x8/4x4)
- **dark layer** x28: 0.00-1.80 s, 208 particles, black/white (flipbook 8x8/4x4, squash, slow-mo)

### VFX_086: heavy impact / ult, white
25 layers, 98 particles, 2.03 s total, 1 beats; 8 flipbook, 5 dark layers.

- **flash** x4: 0.00-0.12 s, 8 particles, white (flipbook 4x4, squash)
- **misc sprite** x2: 0.00-0.37 s, 3 particles, white (flipbook 4x4, squash)
- **dark layer** x5: 0.00-0.42 s, 8 particles, white (flipbook 4x4, squash)
- **smoke / dust** x1: 0.00-0.88 s, 5 particles, white (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.51 s, 7 particles, white
- **fast particles** x3: 0.00-1.58 s, 21 particles, white (flipbook 2x2)
- **streaks / sparks** x7: 0.00-2.03 s, 46 particles, white (flipbook 4x4, squash)

### VFX_090: light hit, white
5 layers, 41 particles, 0.5 s total, 1 beats; 5 flipbook layers.

- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.40 s, 9 particles, white (flipbook 4x4)
- **smoke / dust** x2: 0.00-0.50 s, 32 particles, white (flipbook 4x4, squash)

### VFX_062: medium impact, white
6 layers, 28 particles, 1.2 s total, 1 beats; 2 flipbook, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 4x4/8x8)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_073: heavy impact / ult, white
58 layers, 450 particles, 4.4 s total, 1 beats; 21 flipbook, 1 dark, 6 recolourable layers.

- **flash** x12: 0.00-0.12 s, 39 particles, white (squash)
- **dark layer** x1: 0.00-0.13 s, 14 particles, white (squash)
- **shockwave / burst sprite** x2: 0.00-0.40 s, 4 particles, white
- **flat sprite (ring / crescent / shockwave)** x15: 0.00-1.50 s, 53 particles, white (flipbook 4x4)
- **streaks / sparks** x6: 0.00-1.50 s, 118 particles, white (flipbook 8x8, squash)
- **smoke / dust** x3: 0.00-2.00 s, 17 particles, white (flipbook 4x4, squash)
- **glow / core sprite** x5: 0.00-2.65 s, 7 particles, white (flipbook 4x4)
- **misc sprite** x3: 0.00-3.00 s, 16 particles, white (flipbook 4x4)
- **debris** x2: 0.00-3.55 s, 32 particles, white (flipbook 2x2)
- **fast particles** x9: 0.00-4.40 s, 150 particles, white (flipbook 4x4/8x8)

### VFX_049: aura / looping, white
8 layers, 39 particles, 1.0 s total, 1 beats; 3 looping layers.

- **light** x1: 0.00-0.00 s
- **glow / core sprite** x1: 0.00-0.25 s, 3 particles, white
- **streaks / sparks** x1: 0.00-0.30 s, 5 particles, white
- **misc sprite** x3: 0.00-0.40 s, 16 particles, white (looping)
- **smoke / dust** x1: 0.00-0.50 s, 5 particles, white (looping)
- **embers** x1: 0.00-1.00 s, 10 particles, white

### VFX_053: light hit, red
2 layers, 2 particles, 0.24 s total, 1 beats; 2 dark layers.

- **dark layer** x2: 0.00-0.24 s, 2 particles, red (squash)

### VFX_088: heavy impact / ult, white
121 layers, 438 particles, 1.95 s total, 1 beats; 48 flipbook, 7 dark, 43 recolourable layers.

- **flash** x17: 0.00-0.10 s, 23 particles, white (flipbook 4x4, squash)
- **misc sprite** x6: 0.00-0.50 s, 7 particles, white (flipbook 4x4)
- **shockwave / burst sprite** x2: 0.00-0.55 s, 2 particles, white (flipbook 4x4, held)
- **dark layer** x7: 0.00-1.08 s, 46 particles, white (flipbook 4x4, squash)
- **fast particles** x23: 0.00-1.20 s, 89 particles, white (flipbook 8x8/4x4/2x2, held)
- **glow / core sprite** x4: 0.00-1.43 s, 7 particles, white (flipbook 4x4)
- **debris** x7: 0.00-1.76 s, 64 particles, white (flipbook 8x8, squash, held)
- **streaks / sparks** x12: 0.00-1.86 s, 79 particles, white (flipbook 4x4/8x8, squash, held)
- **flat sprite (ring / crescent / shockwave)** x35: 0.00-1.93 s, 70 particles, white (flipbook 4x4)
- **smoke / dust** x8: 0.00-1.95 s, 50 particles, white (flipbook 4x4)

### VFX_066: medium impact, white
8 layers, 31 particles, 1.2 s total, 1 beats; 4 flipbook, 2 recolourable layers.

- **flash** x3: 0.00-0.15 s, 5 particles, gray (flipbook 4x4/8x8)
- **misc sprite** x1: 0.00-0.26 s, 2 particles, gray (flipbook 4x4)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_010: light hit, red
5 layers, 5 particles, 0.59 s total, 1 beats; 1 flipbook, 2 dark layers.

- **flash** x1: 0.00-0.11 s, 1 particles, red
- **dark layer** x2: 0.00-0.24 s, 2 particles, red (squash)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-0.56 s, 1 particles, white
- **debris** x1: 0.00-0.59 s, 1 particles, red (flipbook 2x2)

### VFX_084: medium impact, blue
16 layers, 25 particles, 1.0 s total, 3 beats.

- **flash** x1: 0.00-0.10 s, 1 particles, blue
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-0.30 s, 1 particles, blue
- **misc sprite** x6: 0.00-0.35 s, 15 particles, blue
- **glow / core sprite** x2: 0.00-0.50 s, 2 particles, blue (squash)
- **smoke / dust** x2: 0.00-0.50 s, 2 particles, blue
- **shockwave / burst sprite** x2: 0.00-0.60 s, 2 particles, blue
- **embers** x2: 0.00-1.00 s, 2 particles, blue (squash)

### VFX_094: heavy impact / ult, white
23 layers, 102 particles, 2.6 s total, 1 beats; 19 flipbook, 7 dark layers.

- **dark layer** x7: 0.00-0.50 s, 10 particles, white (flipbook 4x4, held)
- **misc sprite** x2: 0.00-0.50 s, 4 particles, white (flipbook 4x4, held)
- **flat sprite (ring / crescent / shockwave)** x7: 0.00-1.50 s, 27 particles, white (flipbook 4x4, held)
- **smoke / dust** x4: 0.00-2.00 s, 14 particles, white (flipbook 4x4)
- **fast particles** x3: 0.00-2.60 s, 47 particles, white (flipbook 8x8, held)

### VFX_023: medium impact, orange
8 layers, 84 particles, 0.75 s total, 1 beats; 5 flipbook, 6 dark, 7 slow-mo layers.

- **flash** x1: 0.00-0.05 s, 1 particles, white (slow-mo)
- **streaks / sparks** x1: 0.00-0.54 s, 4 particles, white (flipbook 4x4, squash)
- **dark layer** x6: 0.00-0.75 s, 79 particles, orange/white (flipbook 4x4, squash, slow-mo)

### VFX_045: heavy impact / ult, white
38 layers, 38 particles, 1.12 s total, 1 beats; 28 flipbook, 16 dark, 16 recolourable layers.

- **flash** x4: 0.00-0.07 s, 4 particles, white (squash)
- **fast particles** x2: 0.00-0.10 s, 2 particles, white
- **misc sprite** x4: 0.00-0.35 s, 4 particles, white (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x12: 0.00-0.71 s, 12 particles, white (flipbook 4x4)
- **dark layer** x16: 0.00-1.12 s, 16 particles, white (flipbook 4x4, squash)

### VFX_030: medium impact, orange
13 layers, 24 particles, 0.5 s total, 1 beats; 2 flipbook layers.

- **flash** x4: 0.00-0.10 s, 7 particles, orange (flipbook 4x4)
- **shockwave / burst sprite** x1: 0.00-0.20 s, 1 particles, orange
- **glow / core sprite** x5: 0.00-0.25 s, 10 particles, orange (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.50 s, 6 particles, orange

### VFX_091: aura / looping, white
13 layers, 65 particles, 1.7 s total, 1 beats; 2 flipbook, 1 dark, 11 looping layers.

- **flash** x1: 0.00-0.10 s, 5 particles, white (squash)
- **streaks / sparks** x1: 0.00-0.10 s, 5 particles, white (squash)
- **dark layer** x1: 0.00-0.30 s, 5 particles, white (flipbook 4x4, looping)
- **flat sprite (ring / crescent / shockwave)** x7: 0.00-0.88 s, 35 particles, white (flipbook 4x4, looping)
- **smoke / dust** x3: 0.00-1.70 s, 15 particles, white (looping)

### VFX_056: heavy impact / ult, red
46 layers, 370 particles, 2.15 s total, 2 beats; 24 flipbook, 7 dark, 46 slow-mo layers.

- **flash** x1: 0.07-0.20 s, 1 particles, red (slow-mo)
- **shockwave / burst sprite** x1: 0.07-0.40 s, 2 particles, red (slow-mo)
- **flat sprite (ring / crescent / shockwave)** x5: 0.00-0.99 s, 13 particles, black/red/white (flipbook 4x4, slow-mo)
- **streaks / sparks** x6: 0.00-1.25 s, 63 particles, black/red (flipbook 4x4, squash, slow-mo, held)
- **misc sprite** x12: 0.00-1.45 s, 98 particles, black/red (flipbook 4x4, squash, slow-mo, held)
- **smoke / dust** x7: 0.00-1.83 s, 59 particles, black/red/white (flipbook 4x4, squash, slow-mo, held)
- **debris** x7: 0.00-2.00 s, 84 particles, red (flipbook 4x4/8x8, squash, slow-mo, held)
- **dark layer** x7: 0.00-2.15 s, 50 particles, black/red/white (flipbook 8x8/4x4, squash, slow-mo, held)

### VFX_067: medium impact, white
8 layers, 31 particles, 1.2 s total, 1 beats; 4 flipbook, 2 recolourable layers.

- **flash** x3: 0.00-0.15 s, 5 particles, gray/white (flipbook 8x8/4x4)
- **misc sprite** x1: 0.00-0.26 s, 2 particles, gray (flipbook 4x4)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_075: aura / looping, white
5 layers, 6 particles, 0.16 s total, 1 beats; 2 flipbook, 2 dark, 5 looping layers.

- **dark layer** x2: 0.00-0.16 s, 3 particles, white (flipbook 4x4, squash, looping)
- **streaks / sparks** x3: 0.00-0.16 s, 3 particles, white (flipbook 4x4, squash, looping)

### VFX_015: heavy impact / ult, white
27 layers, 142 particles, 1.8 s total, 1 beats; 15 flipbook, 14 dark, 18 slow-mo layers.

- **flash** x4: 0.00-0.10 s, 4 particles, black/white (squash, slow-mo)
- **glow / core sprite** x1: 0.00-0.20 s, 1 particles, black/white (squash, slow-mo)
- **shockwave / burst sprite** x1: 0.00-0.20 s, 1 particles, black/white (slow-mo)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.80 s, 7 particles, black/white (flipbook 4x4, slow-mo)
- **fast particles** x4: 0.00-1.00 s, 25 particles, black/white (flipbook 4x4/8x8)
- **dark layer** x14: 0.00-1.80 s, 104 particles, black/white (flipbook 4x4/8x8, squash, slow-mo)

### VFX_021: medium impact, red, orange
17 layers, 56 particles, 1.5 s total, 1 beats; 9 flipbook, 8 dark, 17 slow-mo layers.

- **flash** x2: 0.00-0.05 s, 3 particles, gray/white (squash, slow-mo)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white (slow-mo)
- **shockwave / burst sprite** x1: 0.00-0.50 s, 2 particles, white (flipbook 4x4, slow-mo)
- **streaks / sparks** x1: 0.00-1.00 s, 2 particles, white (flipbook 4x4, slow-mo)
- **smoke / dust** x2: 0.00-1.45 s, 3 particles, white (flipbook 4x4, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x2: 0.00-1.48 s, 7 particles, gray/white (slow-mo)
- **dark layer** x8: 0.00-1.50 s, 38 particles, orange/red/white (flipbook 4x4, squash, slow-mo)

### VFX_018: medium impact, white
23 layers, 25 particles, 1.15 s total, 3 beats; 14 flipbook, 12 dark, 23 slow-mo layers.

- **fast particles** x1: 0.00-0.31 s, 1 particles, black/white (flipbook 4x4, slow-mo, held)
- **flash** x4: 0.00-0.42 s, 4 particles, black/white (flipbook 4x4/custom, slow-mo, held)
- **misc sprite** x2: 0.00-0.55 s, 2 particles, black/white (flipbook 4x4, slow-mo, held)
- **streaks / sparks** x1: 0.00-0.55 s, 1 particles, black/white (flipbook 4x4, squash, slow-mo, held)
- **shockwave / burst sprite** x3: 0.00-0.72 s, 3 particles, black/white (flipbook 4x4, slow-mo, held)
- **dark layer** x12: 0.00-1.15 s, 14 particles, black/white (flipbook 4x4/custom, squash, slow-mo, held)

### VFX_026: light hit, orange
4 layers, 13 particles, 0.3 s total, 1 beats; 2 flipbook, 1 dark layers.

- **dark layer** x1: 0.00-0.10 s, 5 particles, orange (flipbook 4x4, squash)
- **flash** x2: 0.00-0.10 s, 7 particles, orange (flipbook 4x4)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, orange

### VFX_077: light hit, cyan
6 layers, 30 particles, 0.5 s total, 1 beats; 6 flipbook layers.

- **flash** x1: 0.00-0.07 s, 1 particles, white (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x4: 0.00-0.40 s, 13 particles, black/cyan (flipbook 4x4)
- **smoke / dust** x1: 0.00-0.50 s, 16 particles, white (flipbook 4x4, squash)

### VFX_055: light hit, red
6 layers, 28 particles, 0.43 s total, 1 beats; 2 flipbook, 1 dark layers.

- **dark layer** x1: 0.00-0.08 s, 5 particles, red (flipbook 2x2)
- **flash** x2: 0.00-0.10 s, 6 particles, red
- **streaks / sparks** x1: 0.00-0.20 s, 10 particles, red (squash)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-0.40 s, 3 particles, white
- **shockwave / burst sprite** x1: 0.00-0.43 s, 4 particles, red (flipbook 4x4)

### VFX_017: medium impact, red, orange
17 layers, 56 particles, 1.5 s total, 1 beats; 9 flipbook, 8 dark, 17 slow-mo layers.

- **flash** x2: 0.00-0.05 s, 3 particles, gray/white (squash, slow-mo)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white (slow-mo)
- **shockwave / burst sprite** x1: 0.00-0.50 s, 2 particles, white (flipbook 4x4, slow-mo)
- **streaks / sparks** x1: 0.00-1.00 s, 2 particles, white (flipbook 4x4, slow-mo)
- **smoke / dust** x2: 0.00-1.45 s, 3 particles, white (flipbook 4x4, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x2: 0.00-1.48 s, 7 particles, gray/white (slow-mo)
- **dark layer** x8: 0.00-1.50 s, 38 particles, orange/red/white (flipbook 4x4, squash, slow-mo)

### VFX_096: heavy impact / ult, white
58 layers, 450 particles, 4.4 s total, 1 beats; 21 flipbook, 1 dark, 6 recolourable layers.

- **flash** x12: 0.00-0.12 s, 39 particles, white (squash)
- **dark layer** x1: 0.00-0.13 s, 14 particles, white (squash)
- **shockwave / burst sprite** x2: 0.00-0.40 s, 4 particles, white
- **flat sprite (ring / crescent / shockwave)** x15: 0.00-1.50 s, 53 particles, white (flipbook 4x4)
- **streaks / sparks** x6: 0.00-1.50 s, 118 particles, white (flipbook 8x8, squash)
- **smoke / dust** x3: 0.00-2.00 s, 17 particles, white (flipbook 4x4, squash)
- **glow / core sprite** x5: 0.00-2.65 s, 7 particles, white (flipbook 4x4)
- **misc sprite** x3: 0.00-3.00 s, 16 particles, white (flipbook 4x4)
- **debris** x2: 0.00-3.55 s, 32 particles, white (flipbook 2x2)
- **fast particles** x9: 0.00-4.40 s, 150 particles, white (flipbook 8x8/4x4)

### VFX_047: medium impact, white
12 layers, 12 particles, 1.5 s total, 1 beats; 7 flipbook layers.

- **flash** x6: 0.00-0.60 s, 12 particles, white (flipbook 4x4/8x8, squash, held)
- **fast particles** x3: 0.00-1.50 s, white (flipbook 4x4, held)
- **flat sprite (ring / crescent / shockwave)** x2: 0.00-1.50 s, white (flipbook 4x4, held)
- **smoke / dust** x1: 0.00-1.50 s, white (held)

### VFX_027: light hit, red
3 layers, 22 particles, 0.67 s total, 1 beats; 2 flipbook, 3 dark layers.

- **dark layer** x3: 0.00-0.67 s, 22 particles, red (flipbook 4x4)

### VFX_046: heavy impact / ult, white
33 layers, 41 particles, 1.35 s total, 1 beats; 24 flipbook, 8 dark, 16 recolourable layers.

- **flash** x2: 0.00-0.07 s, 2 particles, white (squash)
- **fast particles** x1: 0.00-0.10 s, 1 particles, white
- **misc sprite** x4: 0.00-0.35 s, 4 particles, white (flipbook 4x4)
- **dark layer** x8: 0.00-1.12 s, 8 particles, white (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x18: 0.00-1.35 s, 26 particles, white (flipbook 4x4)

### VFX_069: light hit, white
5 layers, 23 particles, 0.6 s total, 1 beats; 2 flipbook layers.

- **flash** x3: 0.00-0.05 s, 13 particles, white
- **smoke / dust** x2: 0.00-0.60 s, 10 particles, white (flipbook 4x4)

### VFX_058: medium impact, white
12 layers, 56 particles, 1.2 s total, 1 beats; 4 flipbook, 2 recolourable layers.

- **flash** x4: 0.00-0.15 s, 8 particles, gray/white (flipbook 8x8/4x4)
- **glow / core sprite** x2: 0.00-0.30 s, 2 particles, white
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-1.20 s, 46 particles, white

### VFX_005: heavy impact / ult, red
21 layers, 70 particles, 2.62 s total, 1 beats; 12 flipbook, 8 dark, 21 slow-mo layers.

- **flash** x1: 0.00-0.05 s, 2 particles, red (squash, slow-mo)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, red (slow-mo)
- **shockwave / burst sprite** x2: 0.00-0.52 s, 5 particles, red (flipbook 4x4, squash, slow-mo)
- **streaks / sparks** x2: 0.00-0.57 s, 11 particles, red (flipbook 4x4, squash, slow-mo)
- **dark layer** x8: 0.00-1.50 s, 38 particles, gray/red (flipbook 4x4, squash, slow-mo)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-2.52 s, 4 particles, black/gray/white (flipbook 4x4, slow-mo)
- **misc sprite** x1: 0.00-2.52 s, 5 particles, gray (slow-mo)
- **smoke / dust** x3: 0.00-2.62 s, 4 particles, black/gray (slow-mo)

### VFX_007: medium impact, orange, green
6 layers, 27 particles, 1.5 s total, 1 beats; 6 flipbook, 5 dark, 6 slow-mo layers.

- **misc sprite** x1: 0.00-1.00 s, 3 particles, orange (flipbook 4x4, slow-mo)
- **dark layer** x5: 0.00-1.50 s, 24 particles, gray/green/white (flipbook 4x4/2x2/8x8, slow-mo)

### VFX_024: light hit, white
5 layers, 25 particles, 0.5 s total, 1 beats; 1 flipbook, 2 dark layers.

- **dark layer** x2: 0.00-0.25 s, 3 particles, white (flipbook 4x4)
- **glow / core sprite** x2: 0.00-0.50 s, 2 particles, white
- **misc sprite** x1: 0.00-0.50 s, 20 particles, white (squash)

### VFX_035: medium impact, red
20 layers, 123 particles, 1.2 s total, 3 beats; 11 flipbook, 5 dark layers.

- **flash** x3: 0.00-0.10 s, 8 particles, red (flipbook 2x2)
- **streaks / sparks** x2: 0.00-0.30 s, 30 particles, red (squash)
- **dark layer** x5: 0.00-0.36 s, 16 particles, red (flipbook 4x4/2x2)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.47 s, 9 particles, red (flipbook 4x4)
- **misc sprite** x1: 0.00-0.50 s, 21 particles, red (flipbook 4x4)
- **glow / core sprite** x3: 0.00-0.80 s, 8 particles, red (flipbook 4x4)
- **smoke / dust** x2: 0.00-1.00 s, 6 particles, black/red
- **fast particles** x1: 0.00-1.20 s, 25 particles, red

### VFX_061: medium impact, white
6 layers, 28 particles, 1.2 s total, 1 beats; 2 flipbook, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 8x8/4x4)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_060: heavy impact / ult, white
48 layers, 422 particles, 4.4 s total, 1 beats; 17 flipbook, 1 dark, 6 recolourable layers.

- **flash** x12: 0.00-0.12 s, 39 particles, white (squash)
- **dark layer** x1: 0.00-0.13 s, 14 particles, white (squash)
- **shockwave / burst sprite** x2: 0.00-0.40 s, 4 particles, white
- **glow / core sprite** x2: 0.00-0.89 s, 4 particles, white
- **flat sprite (ring / crescent / shockwave)** x10: 0.00-1.38 s, 35 particles, white (flipbook 4x4)
- **smoke / dust** x4: 0.00-1.48 s, 60 particles, white (flipbook 4x4, squash)
- **streaks / sparks** x6: 0.00-1.50 s, 118 particles, white (flipbook 8x8, squash)
- **misc sprite** x2: 0.00-3.00 s, 11 particles, white (flipbook 4x4)
- **debris** x2: 0.00-3.55 s, 32 particles, white (flipbook 2x2)
- **fast particles** x7: 0.00-4.40 s, 105 particles, white (flipbook 4x4/8x8)

### VFX_043: medium impact, black
15 layers, 44 particles, 1.2 s total, 1 beats; 13 flipbook, 4 dark, 1 recolourable layers.

- **flash** x3: 0.00-0.15 s, 7 particles, black/gray/white (flipbook 4x4/8x8)
- **glow / core sprite** x1: 0.00-0.20 s, 2 particles, black/gray (flipbook 4x4)
- **misc sprite** x5: 0.00-0.29 s, 21 particles, black/gray (flipbook 4x4)
- **dark layer** x4: 0.00-0.50 s, 5 particles, black/gray (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x2: 0.00-1.20 s, 9 particles, black/gray/white (flipbook 4x4)

### VFX_065: medium impact, white
8 layers, 31 particles, 1.2 s total, 1 beats; 4 flipbook, 2 recolourable layers.

- **flash** x3: 0.00-0.15 s, 5 particles, gray (flipbook 4x4/8x8)
- **misc sprite** x1: 0.00-0.26 s, 2 particles, gray (flipbook 4x4)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_036: medium impact, orange
20 layers, 123 particles, 1.2 s total, 3 beats; 11 flipbook, 5 dark layers.

- **flash** x3: 0.00-0.10 s, 8 particles, orange (flipbook 2x2)
- **streaks / sparks** x2: 0.00-0.30 s, 30 particles, orange (squash)
- **dark layer** x5: 0.00-0.36 s, 16 particles, orange (flipbook 4x4/2x2)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.47 s, 9 particles, orange (flipbook 4x4)
- **misc sprite** x1: 0.00-0.50 s, 21 particles, orange (flipbook 4x4)
- **glow / core sprite** x3: 0.00-0.80 s, 8 particles, orange (flipbook 4x4)
- **smoke / dust** x2: 0.00-1.00 s, 6 particles, black/orange
- **fast particles** x1: 0.00-1.20 s, 25 particles, orange

### VFX_040: medium impact, red
16 layers, 98 particles, 1.2 s total, 1 beats; 10 flipbook, 3 dark, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 8x8/4x4)
- **dark layer** x3: 0.00-0.20 s, 3 particles, red (flipbook 4x4)
- **glow / core sprite** x3: 0.00-0.40 s, 13 particles, red/white (flipbook 4x4)
- **misc sprite** x2: 0.00-0.40 s, 14 particles, black/red (flipbook 4x4)
- **streaks / sparks** x1: 0.00-0.65 s, 25 particles, red (flipbook 4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x5: 0.00-1.20 s, 39 particles, red/white (flipbook 4x4/2x2)

### VFX_064: medium impact, white
16 layers, 62 particles, 1.2 s total, 1 beats; 8 flipbook, 4 recolourable layers.

- **flash** x6: 0.00-0.15 s, 10 particles, gray (flipbook 8x8/4x4)
- **misc sprite** x2: 0.00-0.26 s, 4 particles, gray (flipbook 4x4)
- **glow / core sprite** x2: 0.00-0.30 s, 2 particles, white
- **flat sprite (ring / crescent / shockwave)** x6: 0.00-1.20 s, 46 particles, white

### VFX_089: heavy impact / ult, white
23 layers, 225 particles, 3.5 s total, 1 beats; 2 flipbook, 1 dark layers.

- **flash** x1: 0.00-0.15 s, 4 particles, white
- **streaks / sparks** x1: 0.00-0.17 s, 5 particles, white (squash)
- **misc sprite** x2: 0.00-0.60 s, 16 particles, white
- **flat sprite (ring / crescent / shockwave)** x7: 0.00-1.80 s, 43 particles, white
- **debris** x4: 0.00-2.10 s, 55 particles, white (squash)
- **smoke / dust** x1: 0.00-2.50 s, 2 particles, white (flipbook 8x8)
- **dark layer** x1: 0.00-3.00 s, 10 particles, white
- **fast particles** x6: 0.00-3.50 s, 90 particles, white (flipbook 4x4)

### VFX_037: medium impact, blue
20 layers, 123 particles, 1.2 s total, 3 beats; 11 flipbook, 5 dark layers.

- **flash** x3: 0.00-0.10 s, 8 particles, blue (flipbook 2x2)
- **streaks / sparks** x2: 0.00-0.30 s, 30 particles, blue (squash)
- **dark layer** x5: 0.00-0.36 s, 16 particles, blue (flipbook 4x4/2x2)
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-0.47 s, 9 particles, blue (flipbook 4x4)
- **misc sprite** x1: 0.00-0.50 s, 21 particles, blue (flipbook 4x4)
- **glow / core sprite** x3: 0.00-0.80 s, 8 particles, blue (flipbook 4x4)
- **smoke / dust** x2: 0.00-1.00 s, 6 particles, black/blue
- **fast particles** x1: 0.00-1.20 s, 25 particles, blue

### VFX_070: heavy impact / ult, white
20 layers, 106 particles, 3.0 s total, 1 beats; 11 flipbook, 1 dark layers.

- **dark layer** x1: 0.00-0.20 s, 3 particles, white
- **flat sprite (ring / crescent / shockwave)** x16: 0.00-1.71 s, 38 particles, white (flipbook 4x4/2x2)
- **debris** x1: 0.00-2.00 s, 15 particles, white (flipbook 4x4, squash)
- **smoke / dust** x2: 0.00-3.00 s, 50 particles, white (flipbook 4x4, squash)

### VFX_050: medium impact, white
13 layers, 112 particles, 2.7 s total, 1 beats; 2 flipbook layers.

- **streaks / sparks** x4: 0.00-1.80 s, 40 particles, black/white (flipbook 4x4, squash, held)
- **fast particles** x9: 0.00-2.70 s, 72 particles, black/white (held)

### VFX_054: medium impact, white
7 layers, 11 particles, 1.5 s total, 1 beats; 3 flipbook layers.

- **flash** x1: 0.00-0.60 s, 1 particles, white (flipbook 4x4, held)
- **glow / core sprite** x1: 0.00-0.70 s, 1 particles, white (flipbook 4x4, held)
- **embers** x1: 0.00-1.50 s, 4 particles, white (flipbook 8x8, held)
- **flat sprite (ring / crescent / shockwave)** x4: 0.00-1.50 s, 5 particles, white (held)

### VFX_033: medium impact, white
17 layers, 59 particles, 0.5 s total, 1 beats; 7 flipbook, 1 dark layers.

- **flash** x5: 0.00-0.10 s, 10 particles, black/white (flipbook 4x4, squash)
- **fast particles** x1: 0.00-0.11 s, 3 particles, white
- **dark layer** x1: 0.00-0.40 s, 10 particles, white
- **misc sprite** x2: 0.00-0.40 s, 10 particles, black/white
- **flat sprite (ring / crescent / shockwave)** x7: 0.00-0.45 s, 21 particles, white (flipbook 4x4)
- **glow / core sprite** x1: 0.00-0.50 s, 5 particles, white (flipbook 4x4)

### VFX_081: heavy impact / ult, red, orange
44 layers, 332 particles, 3.0 s total, 1 beats; 18 flipbook, 1 looping layers.

- **flash** x14: 0.00-0.15 s, 38 particles, orange/red (flipbook 4x4, squash)
- **glow / core sprite** x8: 0.00-0.50 s, 22 particles, orange/red/white (flipbook 4x4, squash)
- **debris** x3: 0.00-0.75 s, 105 particles, red (flipbook 4x4, squash)
- **embers** x4: 0.00-1.25 s, 86 particles, red (flipbook 2x2/4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x9: 0.00-2.81 s, 39 particles, red/white (flipbook 4x4)
- **misc sprite** x6: 0.00-3.00 s, 42 particles, orange/red/white (flipbook 4x4, squash, looping)

### VFX_041: medium impact, red
14 layers, 65 particles, 1.2 s total, 1 beats; 9 flipbook, 3 dark, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 8x8/4x4)
- **dark layer** x3: 0.00-0.20 s, 3 particles, red (flipbook 4x4)
- **glow / core sprite** x3: 0.00-0.40 s, 13 particles, red/white (flipbook 4x4)
- **smoke / dust** x1: 0.00-0.69 s, 6 particles, black/red (flipbook 4x4)
- **flat sprite (ring / crescent / shockwave)** x5: 0.00-1.20 s, 39 particles, red/white (flipbook 2x2/4x4)

### VFX_076: aura / looping, white
7 layers, 54 particles, 2.43 s total, 1 beats; 4 flipbook, 6 looping layers.

- **misc sprite** x1: 0.00-0.30 s, 3 particles, white (squash, looping)
- **fast particles** x2: 0.00-1.00 s, 18 particles, white (flipbook 4x4, looping)
- **flat sprite (ring / crescent / shockwave)** x1: 0.00-1.71 s, 11 particles, white (looping)
- **smoke / dust** x3: 0.00-2.43 s, 22 particles, white (flipbook 4x4, looping, held)

### VFX_032: light hit, red
3 layers, 4 particles, 0.3 s total, 1 beats; 2 flipbook layers.

- **flash** x2: 0.00-0.10 s, 3 particles, red (flipbook 4x4)
- **misc sprite** x1: 0.00-0.30 s, 1 particles, red (flipbook 4x4, squash)

### VFX_031: light hit, red
3 layers, 3 particles, 0.3 s total, 1 beats; 3 flipbook layers.

- **misc sprite** x3: 0.00-0.30 s, 3 particles, red (flipbook 4x4, squash)

### VFX_079: heavy impact / ult, red, orange
44 layers, 332 particles, 3.0 s total, 1 beats; 18 flipbook, 1 looping layers.

- **flash** x14: 0.00-0.15 s, 38 particles, orange/red (flipbook 4x4, squash)
- **glow / core sprite** x8: 0.00-0.50 s, 22 particles, orange/red/white (flipbook 4x4, squash)
- **debris** x3: 0.00-0.75 s, 105 particles, red (flipbook 4x4, squash)
- **embers** x4: 0.00-1.25 s, 86 particles, red (flipbook 2x2/4x4, squash)
- **flat sprite (ring / crescent / shockwave)** x9: 0.00-2.81 s, 39 particles, red/white (flipbook 4x4)
- **misc sprite** x6: 0.00-3.00 s, 42 particles, orange/red/white (flipbook 4x4, squash, looping)

### VFX_059: medium impact, white
6 layers, 28 particles, 1.2 s total, 1 beats; 2 flipbook, 1 recolourable layers.

- **flash** x2: 0.00-0.15 s, 4 particles, gray/white (flipbook 8x8/4x4)
- **glow / core sprite** x1: 0.00-0.30 s, 1 particles, white
- **flat sprite (ring / crescent / shockwave)** x3: 0.00-1.20 s, 23 particles, white

### VFX_093: heavy impact / ult, white
20 layers, 106 particles, 3.0 s total, 1 beats; 11 flipbook, 1 dark layers.

- **dark layer** x1: 0.00-0.20 s, 3 particles, white
- **flat sprite (ring / crescent / shockwave)** x16: 0.00-1.71 s, 38 particles, white (flipbook 4x4/2x2)
- **debris** x1: 0.00-2.00 s, 15 particles, white (flipbook 4x4, squash)
- **smoke / dust** x2: 0.00-3.00 s, 50 particles, white (flipbook 4x4, squash)

### VFX_025: light hit, orange
5 layers, 25 particles, 0.5 s total, 1 beats; 1 flipbook, 2 dark layers.

- **dark layer** x2: 0.00-0.25 s, 3 particles, orange (flipbook 4x4)
- **glow / core sprite** x2: 0.00-0.50 s, 2 particles, orange
- **misc sprite** x1: 0.00-0.50 s, 20 particles, orange (squash)

### VFX_022: medium impact, white
8 layers, 24 particles, 1.6 s total, 1 beats; 4 flipbook, 5 dark, 6 slow-mo layers.

- **misc sprite** x2: 0.00-1.04 s, white (squash, slow-mo, held)
- **dark layer** x5: 0.00-1.50 s, 23 particles, white (flipbook 4x4, squash, slow-mo, held)
- **glow / core sprite** x1: 0.00-1.60 s, 1 particles, white (held)
