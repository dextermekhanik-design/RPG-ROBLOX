"""Build vfx catalog (json + markdown) from tree.json."""
import json, colorsys, sys
from collections import Counter

t = json.load(open(sys.argv[1]))
pack = t[0]['children'][0]

def desc(n):
    yield n
    for k in n['children']:
        yield from desc(k)

def hue_name(rgb):
    r, g, b = [x / 255 for x in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.18 or l > 0.93:
        if l > 0.8: return 'white'
        if l < 0.2: return 'black'
        return 'gray'
    h *= 360
    for lim, nm in [(15, 'red'), (40, 'orange'), (65, 'yellow'), (165, 'green'), (195, 'cyan'), (255, 'blue'), (290, 'purple'), (335, 'pink'), (361, 'red')]:
        if h < lim: return nm

entries = []
templates = [c for c in pack['children'] if c['Class'] == 'Part']
templates.sort(key=lambda c: (round(c['props'].get('Position', [0, 0, 0])[2] / 10), c['props'].get('Position', [0, 0, 0])[0]))
for i, tp in enumerate(templates, 1):
    nodes = list(desc(tp))[1:]
    cls = Counter(n['Class'] for n in nodes)
    colors = Counter(); lifemax = 0; dur = 0; burst = 0; loop = 0; counts = 0
    textures = set(); sizes = []; speeds = []
    for n in nodes:
        p = n['props']; a = p.get('Attributes') or {}
        if n['Class'] in ('ParticleEmitter', 'Beam', 'Trail'):
            cs = p.get('Color') or []
            for pt in cs:
                colors[hue_name(pt[1:])] += 1
            if p.get('Texture'): textures.add(p['Texture'])
        if n['Class'] == 'ParticleEmitter':
            life = (p.get('Lifetime') or [0, 0])[1]
            lifemax = max(lifemax, life)
            d = a.get('EmitDelay', 0) or 0
            dur = max(dur, d + (a.get('EmitDuration', 0) or 0) + life)
            if 'EmitCount' in a:
                burst += 1; counts += a['EmitCount'] or 0
            if p.get('Enabled'): loop += 1
            sz = p.get('Size') or []
            if sz: sizes.append(max(v[1] for v in sz))
            sp = p.get('Speed') or [0, 0]
            speeds.append(sp[1])
    chroma = [(c, k) for c, k in colors.most_common() if c not in ('white', 'gray', 'black')]
    mono = [c for c, _ in colors.most_common() if c in ('white', 'gray', 'black')]
    palette = [c for c, _ in chroma[:2]] or mono[:1] or ['white']
    maxsize = max(sizes) if sizes else 0
    maxspeed = max(speeds) if speeds else 0
    # heuristic kind
    pe = cls['ParticleEmitter']
    if cls['Beam']:
        kind = 'beam / slash'
    elif lifemax >= 1.0 and palette[0] in ('gray', 'black', 'white') and maxspeed < 120:
        kind = 'smoke / dust'
    elif dur <= 0.6 and pe <= 6:
        kind = 'small hit spark'
    elif dur <= 1.2 or (maxsize < 40 and counts < 150):
        kind = 'impact burst'
    elif pe >= 15 or counts >= 150:
        kind = 'big impact / ultimate'
    else:
        kind = 'lingering effect'
    entries.append({
        'id': f'VFX_{i:03d}',
        'index_in_folder': pack['children'].index(tp),
        'kind_guess': kind,
        'palette': palette,
        'emitters': pe, 'beams': cls['Beam'], 'trails': cls['Trail'], 'lights': cls['PointLight'] + cls['SurfaceLight'],
        'attachments': cls['Attachment'],
        'burst_emitters': burst, 'looping_emitters': loop,
        'total_particles_per_play': int(counts),
        'duration_s': round(dur, 2), 'max_particle_size': round(maxsize, 1), 'max_speed': round(maxspeed),
        'textures': sorted(textures),
        'position': tp['props'].get('Position'),
    })

trails = next(c for c in pack['children'] if c['Name'] == 'Trails')
trail_entries = []
for i, tp in enumerate(trails['children'], 1):
    tr = [n for n in desc(tp) if n['Class'] == 'Trail']
    cols = Counter(hue_name(pt[1:]) for n in tr for pt in (n['props'].get('Color') or []))
    trail_entries.append({'id': f'TRAIL_{i:02d}', 'trails': len(tr),
                          'palette': [c for c, _ in cols.most_common(2)],
                          'lifetime': max((n['props'].get('Lifetime') or 0) for n in tr),
                          'textures': sorted({n['props'].get('Texture') for n in tr if n['props'].get('Texture')})})

json.dump({'effects': entries, 'trails': trail_entries}, open(sys.argv[2], 'w'), indent=1)

kinds = Counter(e['kind_guess'] for e in entries)
md = ['# Combat VFX Pack catalog', '',
      f'{len(entries)} effect templates + {len(trail_entries)} trail templates, generated from `Roblox_VFX_DEXTERWYATT.rbxm`.', '',
      'Every template in Studio is a Part named `VFXTemplate`. The IDs here (VFX_001...) are assigned by position in the showcase grid '
      '(rows front-to-back, left-to-right). `kind` and `palette` are **guesses from the emitter settings** (lifetime, speed, colour, beams), '
      'not names from the pack author. Rename templates in Studio to match these IDs (see `scripts/RenameTemplates.lua`) and correct any kind that looks wrong when you preview it.', '',
      '## Summary by kind', '']
md += [f'- **{k}**: {v}' for k, v in kinds.most_common()]
md += ['', '## Effects', '',
       '| ID | kind (guess) | colours | emitters | beams | particles / play | duration (s) | max size | max speed |',
       '|---|---|---|---|---|---|---|---|---|']
for e in entries:
    md.append(f"| {e['id']} | {e['kind_guess']} | {', '.join(e['palette'])} | {e['emitters']} | {e['beams']} | {e['total_particles_per_play']} | {e['duration_s']} | {e['max_particle_size']} | {e['max_speed']} |")
md += ['', '## Trails (folder `Trails`)', '', '| ID | trails | colours | lifetime (s) |', '|---|---|---|---|']
for e in trail_entries:
    md.append(f"| {e['id']} | {e['trails']} | {', '.join(e['palette'])} | {e['lifetime']} |")
md += ['', 'Texture asset IDs per effect are in `vfx-catalog.json`.', '']
open(sys.argv[3], 'w').write('\n'.join(md))
print(kinds, len(entries), len(trail_entries))
