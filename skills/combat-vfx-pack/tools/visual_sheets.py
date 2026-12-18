"""Crop, label and sheet the Studio captures of every effect.
Usage: python3 visual_sheets.py raw_dir notes.tsv vfx-breakdown.json out_dir
raw_dir holds VFX_###.jpg captures: three copies of the effect frozen at three times, left to right."""
import sys, os, json, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont

raw_dir, notes_path, bd_path, out_dir = sys.argv[1:5]
os.makedirs(os.path.join(out_dir, 'effects'), exist_ok=True)

# effects captured with the short timing (0.03 / 0.12 / 0.35 s) instead of 0.06 / 0.3 / 0.9 s
SHORT = {24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 39, 42, 44, 52, 53, 55, 69, 77, 78, 82, 90}
kinds = {e['id']: e['kind'] for e in json.load(open(bd_path))['effects']}

def font(size, bold=False):
    for p in (['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'] if bold else []) + ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

F_TITLE, F_SMALL = font(17, True), font(13)
BG = (24, 26, 31)
FG = (235, 236, 240)
MUTED = (150, 155, 165)

def content_rows(a):
    g = a.astype(np.int16).mean(axis=2)
    h, w = g.shape
    bg = np.median(g, axis=1, keepdims=True) + np.median(g, axis=0, keepdims=True) - np.median(g)
    diff = np.abs(g - bg)
    mask = diff > 22
    mask[:, :70] = False          # left edge: unrelated objects of the host place
    mask[:90, w - 90:] = False    # view cube
    mask[:30, :] = False          # sky strip
    mask[int(h * 0.7):, :int(w * 0.3)] = False  # lighter floor corner bottom-left
    weights = mask.sum(axis=1).astype(float)
    if weights.sum() < 50:
        return int(h * 0.55)
    return int((weights * np.arange(h)).sum() / weights.sum())

out_paths = []
notes = dict(l.rstrip('\n').split('\t', 1) for l in open(notes_path) if '\t' in l)
for path in sorted(glob.glob(os.path.join(raw_dir, 'VFX_*.jpg'))):
    eid = os.path.basename(path)[:-4]
    num = int(eid[4:])
    im = Image.open(path).convert('RGB')
    a = np.asarray(im)
    h, w = a.shape[:2]
    c = content_rows(a)
    H = 320
    y0 = min(max(30, c - H // 2), h - H)
    y1 = y0 + H
    crop = im.crop((0, y0, w, y1))
    times = ('0.03 s', '0.12 s', '0.35 s') if num in SHORT else ('0.06 s', '0.3 s', '0.9 s')
    xs = (0.5 - 0.31, 0.5, 0.5 + 0.31) if num not in SHORT else (0.5 - 0.33, 0.5, 0.5 + 0.33)
    head, foot = 34, 26
    card = Image.new('RGB', (w, crop.height + head + foot), BG)
    card.paste(crop, (0, head))
    d = ImageDraw.Draw(card)
    d.text((12, 8), eid, font=F_TITLE, fill=FG)
    d.text((12 + d.textlength(eid, font=F_TITLE) + 12, 11), kinds.get(eid, ''), font=F_SMALL, fill=MUTED)
    for x, t in zip(xs, times):
        tw = d.textlength(t, font=F_SMALL)
        d.text((x * w - tw / 2, head + crop.height + 5), t, font=F_SMALL, fill=MUTED)
    p = os.path.join(out_dir, 'effects', eid + '.jpg')
    card.save(p, quality=88)
    out_paths.append((eid, p))

# contact sheets: 3 columns x 4 rows per sheet
cols, rows = 3, 4
tw = 440
cards = [(eid, Image.open(p)) for eid, p in out_paths]
for s in range(0, len(cards), cols * rows):
    chunk = cards[s:s + cols * rows]
    thumbs = []
    for eid, c in chunk:
        r = tw / c.width
        thumbs.append(c.resize((tw, int(c.height * r)), Image.LANCZOS))
    th = max(t.height for t in thumbs)
    sheet = Image.new('RGB', (cols * tw + (cols + 1) * 8, rows * th + (rows + 1) * 8), (12, 13, 16))
    for i, t in enumerate(thumbs):
        cx, cy = i % cols, i // cols
        sheet.paste(t, (8 + cx * (tw + 8), 8 + cy * (th + 8)))
    used_rows = (len(thumbs) + cols - 1) // cols
    sheet = sheet.crop((0, 0, sheet.width, used_rows * (th + 8) + 8))
    first, last = chunk[0][0], chunk[-1][0]
    sheet.save(os.path.join(out_dir, f'sheet_{first[4:]}-{last[4:]}.jpg'), quality=85)
print(len(out_paths), 'cards')
