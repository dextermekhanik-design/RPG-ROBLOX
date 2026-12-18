"""Draw every effect's layer timeline in one image.
Usage: python3 timeline_chart.py vfx-breakdown.json out.png"""
import json, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import defaultdict

data = json.load(open(sys.argv[1]))['effects']
data.sort(key=lambda e: e['id'])

ORDER = ['flash', 'glow / core sprite', 'shockwave / burst sprite', 'flat sprite (ring / crescent / shockwave)',
         'beam / slash arc', 'streaks / sparks', 'fast particles', 'dark layer', 'misc sprite', 'embers',
         'debris', 'smoke / dust', 'aura (looping)']
COL = {'flash': '#f5c400', 'glow / core sprite': '#ff9a3c', 'shockwave / burst sprite': '#e8590c',
       'flat sprite (ring / crescent / shockwave)': '#d6336c', 'beam / slash arc': '#ae3ec9',
       'streaks / sparks': '#4263eb', 'fast particles': '#1c7ed6', 'dark layer': '#212529',
       'misc sprite': '#868e96', 'embers': '#f76707', 'debris': '#795548', 'smoke / dust': '#adb5bd',
       'aura (looping)': '#2b8a3e'}

n = len(data)
fig, ax = plt.subplots(figsize=(13, 0.26 * n + 2.2), dpi=110)
for row, e in enumerate(data):
    y = n - 1 - row
    groups = defaultdict(list)
    for l in e['layer_list']:
        if l['role'] in COL:
            groups[l['role']].append(l)
    roles = [r for r in ORDER if r in groups]
    h = 0.8 / max(len(roles), 1)
    for i, r in enumerate(roles):
        s = min(l['start'] for l in groups[r]); en = max(l['end'] for l in groups[r])
        ax.barh(y + 0.4 - h * (i + 0.5), max(en - s, 0.03), left=s, height=h * 0.9, color=COL[r], linewidth=0)
    ax.text(-0.04, y, f"{e['id']}  {e['kind']}", ha='right', va='center', fontsize=7.5, color='#222')
    ax.text(e['total_s'] + 0.04, y, f"{e['layers']} layers", va='center', fontsize=6.5, color='#666')
ax.set_ylim(-1, n)
ax.set_xlim(0, max(e['total_s'] for e in data) + 0.6)
ax.set_yticks([])
ax.set_xlabel('seconds after the effect is played')
ax.grid(axis='x', color='#e9ecef', linewidth=0.8)
ax.set_axisbelow(True)
for s in ('top', 'right', 'left'):
    ax.spines[s].set_visible(False)
handles = [plt.Rectangle((0, 0), 1, 1, color=COL[r]) for r in ORDER]
H = 0.26 * n + 2.2
fig.legend(handles, ORDER, loc='upper center', bbox_to_anchor=(0.55, 1 - 0.45 / H), ncol=5, fontsize=7.5, frameon=False)
fig.suptitle('Combat VFX Pack: when each layer type is visible, per effect', fontsize=11, y=1 - 0.12 / H)
plt.subplots_adjust(left=0.2, right=0.98, top=1 - 1.35 / H, bottom=0.6 / H)
plt.savefig(sys.argv[2])
