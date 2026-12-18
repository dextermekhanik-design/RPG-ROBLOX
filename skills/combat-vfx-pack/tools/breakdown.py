"""Layer-by-layer breakdown of every effect in the pack.
Usage: python3 breakdown.py tree.json vfx-catalog.json out_breakdown.md out_breakdown.json
Classifies every ParticleEmitter / Beam / Trail by its role, builds a timeline per effect
and pack-wide stats (techniques, timing, texture library)."""
import json, sys, colorsys, statistics as st
from collections import Counter, defaultdict

tree = json.load(open(sys.argv[1]))
catalog = json.load(open(sys.argv[2]))
pack = tree[0]['children'][0]

ORIENT = {0: 'FacingCamera', 1: 'FacingCameraWorldUp', 2: 'VelocityParallel', 3: 'VelocityPerpendicular'}
FLIP = {0: None, 1: '2x2', 2: '4x4', 3: '8x8', 4: 'custom'}
FLIPMODE = {0: 'Loop', 1: 'OneShot', 2: 'PingPong', 3: 'Random'}
SHAPE = {0: 'Box', 1: 'Sphere', 2: 'Cylinder', 3: 'Disc'}
DIRS = {0: 'Right', 1: 'Top', 2: 'Back', 3: 'Left', 4: 'Bottom', 5: 'Front'}

def desc(n):
    yield n
    for k in n['children']:
        yield from desc(k)

def hue_name(rgb):
    r, g, b = [x / 255 for x in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.18 or l > 0.93:
        return 'white' if l > 0.8 else ('black' if l < 0.2 else 'gray')
    h *= 360
    for lim, nm in [(15, 'red'), (40, 'orange'), (65, 'yellow'), (165, 'green'), (195, 'cyan'), (255, 'blue'), (290, 'purple'), (335, 'pink'), (361, 'red')]:
        if h < lim:
            return nm

def seq_max(seq):
    return max((v[1] for v in seq), default=0)

def seq_at(seq, t):
    if not seq: return 0
    for a, b in zip(seq, seq[1:]):
        if a[0] <= t <= b[0]:
            k = (t - a[0]) / ((b[0] - a[0]) or 1)
            return a[1] + (b[1] - a[1]) * k
    return seq[-1][1]

def role_of(p, a):
    life = (p.get('Lifetime') or [0, 0])[1]
    speed = (p.get('Speed') or [0, 0])[1]
    size = p.get('Size') or []
    s0, s1, smax = seq_at(size, 0), seq_at(size, 1), seq_max(size)
    le = p.get('LightEmission', 0)
    orient = ORIENT.get(p.get('Orientation'), '?')
    squash = any(abs(v[1]) > 0.01 for v in (p.get('Squash') or []))
    acc = p.get('Acceleration') or [0, 0, 0]
    cols = [hue_name(c[1:]) for c in (p.get('Color') or [])]
    flip = FLIP.get(p.get('FlipbookLayout'))
    grows = s1 > max(s0, 0.01) * 2 or (s0 < 0.2 * smax)
    if le < 0:
        return 'dark layer'
    if life <= 0.15 and speed < 5:
        return 'flash'
    if orient == 'VelocityPerpendicular' and speed < 5 and grows:
        return 'flat sprite (ring / crescent / shockwave)'
    if speed < 5 and grows and smax >= 8 and life <= 0.6:
        return 'shockwave / burst sprite'
    if acc[1] < -10 and le < 0.5:
        return 'debris'
    if speed >= 40 and (orient == 'VelocityParallel' or squash):
        return 'streaks / sparks'
    if speed >= 40:
        return 'fast particles'
    if le <= 0.3 and life >= 0.5:
        return 'smoke / dust'
    if p.get('Enabled') and p.get('LockedToPart'):
        return 'aura (looping)'
    if life >= 0.6 and smax < 2 and le >= 0.5:
        return 'embers'
    if speed < 5 and le >= 0.5:
        return 'glow / core sprite'
    return 'misc sprite'

effects = {c['index_in_folder']: c for c in catalog['effects']}
out_effects = []
all_layers = []
tex_roles = defaultdict(Counter)

for idx, tp in enumerate(pack['children']):
    if idx not in effects:
        continue
    meta = effects[idx]
    layers = []
    for n in desc(tp):
        p = n['props']; a = p.get('Attributes') or {}
        if n['Class'] == 'ParticleEmitter':
            role = role_of(p, a)
            delay = a.get('EmitDelay', 0) or 0
            dur = a.get('EmitDuration', 0) or 0
            life = (p.get('Lifetime') or [0, 0])[1]
            L = {
                'type': 'ParticleEmitter', 'role': role,
                'start': round(delay, 3), 'end': round(delay + dur + life, 3),
                'count': a.get('EmitCount'), 'duration': dur,
                'lifetime': p.get('Lifetime'), 'speed': p.get('Speed'),
                'max_size': round(seq_max(p.get('Size') or []), 2),
                'light_emission': p.get('LightEmission'), 'brightness': p.get('Brightness'),
                'orientation': ORIENT.get(p.get('Orientation')),
                'flipbook': FLIP.get(p.get('FlipbookLayout')),
                'flipbook_mode': FLIPMODE.get(p.get('FlipbookMode')) if FLIP.get(p.get('FlipbookLayout')) else None,
                'shape': SHAPE.get(p.get('Shape')), 'direction': DIRS.get(p.get('EmissionDirection')),
                'squash': any(abs(v[1]) > 0.01 for v in (p.get('Squash') or [])),
                'drag': p.get('Drag'), 'acceleration': p.get('Acceleration'),
                'locked': p.get('LockedToPart'), 'looping': bool(p.get('Enabled')),
                'colors': sorted({hue_name(c[1:]) for c in (p.get('Color') or [])}),
                'timescale': [a.get('TimeScale_Start'), a.get('TimeScale_End'), a.get('TimeScale_Duration')] if 'TimeScale_Start' in a else None,
                'recolorable': any(k in a for k in ('Recolor', 'Colorable', 'recolorable', 'customColor')),
                'texture': p.get('Texture'),
            }
            layers.append(L)
            if L['texture']:
                tex_roles[L['texture']][role] += 1
        elif n['Class'] in ('Beam', 'Trail'):
            delay = a.get('EmitDelay', 0) or 0
            dur = a.get('EmitDuration', 0) or 0
            layers.append({'type': n['Class'], 'role': 'beam / slash arc' if n['Class'] == 'Beam' else 'trail',
                           'start': round(delay, 3), 'end': round(delay + dur, 3), 'duration': dur,
                           'texture': p.get('Texture'), 'texture_speed': p.get('TextureSpeed'),
                           'curve': [p.get('CurveSize0'), p.get('CurveSize1')], 'width': [p.get('Width0'), p.get('Width1')],
                           'colors': sorted({hue_name(c[1:]) for c in (p.get('Color') or [])}), 'light_emission': p.get('LightEmission')})
        elif n['Class'] in ('PointLight', 'SurfaceLight', 'Highlight'):
            layers.append({'type': n['Class'], 'role': 'light' if 'Light' in n['Class'] else 'highlight', 'start': 0, 'end': 0})
    all_layers += layers
    roles = Counter(l['role'] for l in layers)
    starts = sorted({l['start'] for l in layers})
    pe = [l for l in layers if l['type'] == 'ParticleEmitter']
    total = max((l['end'] for l in layers), default=0)
    # phases by start time
    phases = []
    for s in starts:
        rs = Counter(l['role'] for l in layers if l['start'] == s)
        phases.append((s, rs))
    # better kind from role mix
    looping = sum(1 for l in pe if l.get('looping'))
    dark = roles['dark layer']
    if looping >= max(3, len(pe) // 2):
        kind = 'aura / looping'
    elif roles['beam / slash arc'] + roles['trail']:
        kind = 'slash / beam'
    elif roles['smoke / dust'] >= max(1, len(pe) * 0.5) and roles['streaks / sparks'] <= 1:
        kind = 'smoke / dust'
    elif len(pe) <= 6 and total <= 0.8:
        kind = 'light hit'
    elif len(pe) >= 25 or (meta['total_particles_per_play'] >= 200) or total >= 2.0 and len(pe) >= 15:
        kind = 'heavy impact / ult'
    else:
        kind = 'medium impact'
    flip = sum(1 for l in pe if l.get('flipbook'))
    out_effects.append({
        'id': meta['id'], 'kind': kind, 'palette': meta['palette'],
        'layers': len(layers), 'roles': dict(roles.most_common()),
        'total_s': round(total, 2), 'beats': len(starts),
        'first_start': starts[0] if starts else 0, 'last_start': starts[-1] if starts else 0,
        'flipbooks': flip, 'dark_layers': dark, 'looping_layers': looping,
        'timescale_layers': sum(1 for l in pe if l.get('timescale')),
        'recolorable_layers': sum(1 for l in pe if l.get('recolorable')),
        'particles': meta['total_particles_per_play'],
        'phases': [[s, dict(r)] for s, r in phases],
        'layer_list': layers,
    })

json.dump({'effects': out_effects}, open(sys.argv[4], 'w'), indent=1)

# ---------- pack-wide stats ----------
pe_all = [l for l in all_layers if l['type'] == 'ParticleEmitter']
R = Counter(l['role'] for l in all_layers)
def med(xs): return round(st.median(xs), 3) if xs else 0
role_stats = {}
for role in R:
    ls = [l for l in pe_all if l['role'] == role]
    if not ls: continue
    role_stats[role] = {
        'n': len(ls),
        'life': med([l['lifetime'][1] for l in ls if l['lifetime']]),
        'speed': med([l['speed'][1] for l in ls if l['speed']]),
        'size': med([l['max_size'] for l in ls]),
        'count': med([l['count'] for l in ls if l['count'] is not None]),
        'le': med([l['light_emission'] for l in ls if l['light_emission'] is not None]),
        'start': med([l['start'] for l in ls]),
        'orient': Counter(l['orientation'] for l in ls).most_common(1)[0][0],
        'flip': round(100 * sum(1 for l in ls if l['flipbook']) / len(ls)),
        'locked': round(100 * sum(1 for l in ls if l['locked']) / len(ls)),
    }
kinds = Counter(e['kind'] for e in out_effects)

md = []
w = md.append
w('# Combat VFX Pack breakdown')
w('')
w(f"A layer-by-layer study of all {len(out_effects)} effects in `assets/CombatVFXPack.rbxm`, produced by `tools/breakdown.py` "
  "from the emitter settings. Roles (flash, shockwave, sparks, smoke...) are inferred from lifetime, speed, size curve, orientation "
  "and LightEmission, so treat them as a strong guess and confirm by previewing in Studio. The texture images themselves were not viewed.")
w('')
w('## 1. How this pack builds an effect')
w('')
w(f"- **Every effect is a stack of layers, not one emitter.** Median {med([e['layers'] for e in out_effects])} layers per effect "
  f"(range {min(e['layers'] for e in out_effects)} to {max(e['layers'] for e in out_effects)}).")
w(f"- **Nearly everything is a burst.** {sum(1 for l in pe_all if l['count'] is not None)} of {len(pe_all)} emitters carry `EmitCount`; "
  f"only {sum(1 for l in pe_all if l['looping'])} are left Enabled (auras). Median EmitCount is {med([l['count'] for l in pe_all if l['count'] is not None])}: "
  "a handful of big, well-shaped particles rather than hundreds of small ones.")
nz = sum(1 for l in pe_all if l['start'] > 0)
w(f"- **Timing comes from lifetimes, not delays.** Only {nz} of {len(pe_all)} emitters have an EmitDelay above 0, and "
  f"{sum(1 for e in out_effects if e['beats'] == 1)} of {len(out_effects)} effects fire every layer on the same frame. The phases come from layering "
  "lifetimes: flashes die within ~0.1 s, shockwaves and sparks within ~0.3-0.7 s, smoke and debris linger ~1 s. "
  "Size and Transparency curves shape each layer inside its lifetime. The release, impact and linger phases are there; **there is no anticipation/wind-up layer in any effect**, so charge-ups have to be built separately.")
w(f"- **The tiny-speed trick.** {sum(1 for l in pe_all if l['speed'] and l['speed'][1] < 0.01)} emitters have a Speed below 0.01 studs/s. The particle effectively stays put, "
  "but it still has a direction, so VelocityPerpendicular/Parallel orientation works. That's how flat rings and crescents get pointed in the emission direction.")
w(f"- **Held emitters.** {sum(1 for l in pe_all if (l['duration'] or 0) > 0)} emitters use EmitDuration, staying on for a set time (often 1-2 s) for sustained sparks, smoke or auras.")
w(f"- **Flipbooks carry the detail.** {sum(1 for l in pe_all if l['flipbook'])} emitters ({round(100*sum(1 for l in pe_all if l['flipbook'])/len(pe_all))}%) use flipbook sheets, "
  f"mostly {Counter(l['flipbook'] for l in pe_all if l['flipbook']).most_common(1)[0][0]} in {Counter(l['flipbook_mode'] for l in pe_all if l['flipbook']).most_common(1)[0][0]} mode: "
  "animated smoke, fire and impact sprites instead of static images.")
w(f"- **Orientation is used deliberately.** VelocityPerpendicular {Counter(l['orientation'] for l in pe_all)['VelocityPerpendicular']}, "
  f"VelocityParallel {Counter(l['orientation'] for l in pe_all)['VelocityParallel']}, FacingCamera {Counter(l['orientation'] for l in pe_all)['FacingCamera']}. "
  "Perpendicular sprites lie flat to their direction: ground rings, crescents and shockwave discs. Parallel sprites stretch along their flight: sparks and speed streaks.")
w(f"- **Dark layers with negative LightEmission.** {R['dark layer']} emitters use LightEmission below 0 (-1 to -5). "
  "Negative LightEmission darkens what is behind the particle, which gives the black ink, shadow and contrast layer under bright cores (the 'dark base' in your roblox-vfx-sfx quality bar).")
w(f"- **Stretch for speed.** {sum(1 for l in pe_all if l['squash'])} emitters use Squash to turn round sprites into streaks.")
w(f"- **Drag stops bursts sharply.** {sum(1 for l in pe_all if (l['drag'] or 0) > 0)} emitters have Drag above 0: particles shoot out fast and stop, the snappy anime look.")
w(f"- **LockedToPart** on {sum(1 for l in pe_all if l['locked'])} emitters, so those layers ride with the attachment (useful when the template is welded to a moving character).")
w(f"- **Slow-motion layers.** {sum(1 for l in pe_all if l['timescale'])} emitters tween `TimeScale` (TimeScale_Start/End/Duration attributes) for a slowed hit-stop feel.")
w(f"- **Recolour hooks.** {sum(1 for l in pe_all if l['recolorable'])} emitters are marked Recolor/Colorable, so those effects are meant to be tinted per character.")
w('')
w('## 2. Layer recipes (pack medians per role)')
w('')
w('Use these as starting values when building your own layer of the same kind.')
w('')
w('| Role | Emitters | Lifetime (s) | Speed | Max size | EmitCount | LightEmission | Starts at (s) | Usual orientation | Flipbook % | Locked % |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for role, s in sorted(role_stats.items(), key=lambda x: -x[1]['n']):
    w(f"| {role} | {s['n']} | {s['life']} | {s['speed']} | {s['size']} | {s['count']} | {s['le']} | {s['start']} | {s['orient']} | {s['flip']} | {s['locked']} |")
w('')
w('Other layer types: ' + ', '.join(f"{k} {v}" for k, v in R.items() if k in ('beam / slash arc', 'trail', 'light', 'highlight')) + '.')
w('')
w('## 3. Effects by kind')
w('')
for k, v in kinds.most_common():
    ids = sorted(e['id'] for e in out_effects if e['kind'] == k)
    w(f"- **{k}** ({v}): {', '.join(ids)}")
w('')
w('## 4. Texture library')
w('')
w(f"{len(tex_roles)} unique textures. The most reused ones, with the role they mostly play, are the pack's core sprite kit. Reuse them for your own effects. "
  "Open an ID in the Toolbox or Asset Manager to see the image.")
w('')
w('| Texture | Uses | Main role |')
w('|---|---|---|')
for tex, rc in sorted(tex_roles.items(), key=lambda x: -sum(x[1].values()))[:40]:
    w(f"| `{tex}` | {sum(rc.values())} | {rc.most_common(1)[0][0]} |")
w('')
fam = defaultdict(list)
for e in out_effects:
    fam[frozenset(l.get('texture') for l in e['layer_list'] if l.get('texture'))].append(e)
fams = sorted((sorted(v, key=lambda e: e['id']) for v in fam.values() if len(v) > 1), key=lambda v: v[0]['id'])
w('## 5. Families (same effect, different version)')
w('')
w(f"{sum(len(v) for v in fams)} effects belong to {len(fams)} families that use exactly the same textures, so the pack holds about "
  f"{len(out_effects) - sum(len(v) - 1 for v in fams)} distinct designs. Inside a family the layers match; what changes is the colour, "
  "or (when the colours match too) size, rotation or speed. Use a family as one move with colour or strength variants.")
w('')
for v in fams:
    same = len({(len(e['layer_list']), e['total_s']) for e in v}) == 1
    w(f"- {', '.join(e['id'] + ' (' + '/'.join(e['palette']) + ')' for e in v)}" + ('' if same else ' - layer counts differ slightly'))
w('')
w('## 6. Effect by effect')
w('')
w('Many layers list only white/black/gray: their colour comes from the texture image itself, with the ColorSequence left white. '
  'Those effects are tinted by the texture, and only recolourable ones should be recoloured in code.')
w('')
w('Each line is a layer group: how many emitters play that role, how long they are visible, their colours, and notable settings. '
  'Windows are start to end of the longest particle (seconds). Sorted by when they finish, so it reads as release > impact > linger.')
w('')
for e in out_effects:
    w(f"### {e['id']}: {e['kind']}, {', '.join(e['palette'])}")
    extras = []
    if e['flipbooks']: extras.append(f"{e['flipbooks']} flipbook")
    if e['dark_layers']: extras.append(f"{e['dark_layers']} dark")
    if e['looping_layers']: extras.append(f"{e['looping_layers']} looping")
    if e['timescale_layers']: extras.append(f"{e['timescale_layers']} slow-mo")
    if e['recolorable_layers']: extras.append(f"{e['recolorable_layers']} recolourable")
    w(f"{e['layers']} layers, {e['particles']} particles, {e['total_s']} s total, {e['beats']} beats"
      + (f"; {', '.join(extras)} layers" if extras else '') + '.')
    w('')
    groups = defaultdict(list)
    for l in e['layer_list']:
        groups[l['role']].append(l)
    rows = []
    for role, ls in groups.items():
        st0 = min(l['start'] for l in ls); en = max(l['end'] for l in ls)
        cols = sorted({c for l in ls for c in (l.get('colors') or [])})
        notes = []
        fl = Counter(l.get('flipbook') for l in ls if l.get('flipbook'))
        if fl: notes.append('flipbook ' + '/'.join(fl))
        if any(l.get('squash') for l in ls): notes.append('squash')
        if any(l.get('looping') for l in ls): notes.append('looping')
        if any(l.get('timescale') for l in ls): notes.append('slow-mo')
        if any((l.get('duration') or 0) > 0 for l in ls): notes.append('held')
        cnt = sum((l.get('count') or 0) for l in ls)
        rows.append((en, f"- **{role}** x{len(ls)}: {st0:.2f}-{en:.2f} s" + (f", {int(cnt)} particles" if cnt else '')
                     + (f", {'/'.join(cols)}" if cols else '') + (f" ({', '.join(notes)})" if notes else '')))
    for _, r in sorted(rows):
        w(r)
    w('')
open(sys.argv[3], 'w').write('\n'.join(md))

# keep the catalog's kind column in sync with this better classification
kind_by_id = {e['id']: e['kind'] for e in out_effects}
for c in catalog['effects']:
    c['kind_guess'] = kind_by_id.get(c['id'], c['kind_guess'])
json.dump(catalog, open(sys.argv[2], 'w'), indent=1)
cat_md = sys.argv[2].replace('.json', '.md')
try:
    lines = open(cat_md).read().split('\n')
    out = []
    for ln in lines:
        if ln.startswith('| VFX_'):
            cells = ln.split(' | ')
            cells[1] = kind_by_id.get(cells[0][2:], cells[1])
            ln = ' | '.join(cells)
        out.append(ln)
    txt = '\n'.join(out)
    import re
    summary = '\n'.join(f'- **{k}**: {v}' for k, v in kinds.most_common())
    txt = re.sub(r'## Summary by kind\n\n(?:- .*\n)+', '## Summary by kind\n\n' + summary + '\n', txt)
    open(cat_md, 'w').write(txt)
except FileNotFoundError:
    pass
print(kinds, R.most_common())
