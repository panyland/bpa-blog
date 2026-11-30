"""Figures for "Skeletal muscle structure and fibre types".
Run from the repo root: python3 tools/fig_muscle.py
  -> posts/skeletal-muscle-structure-and-fibre-types/fig-1.svg (muscle -> sarcomere), fig-2.svg (fibre type mosaics)"""
import math, random

DIR = 'posts/skeletal-muscle-structure-and-fibre-types'
ACC = '#6f9ccc'
DEFS = '''<defs>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
</defs>'''


def svg(w, h, body, text):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{DEFS}\n'
            f'<rect width="{w}" height="{h}" fill="#fff"/>\n'
            f'<g fill="none" stroke="#444" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">\n{body}\n</g>\n'
            f'<g font-family="Open Sans, sans-serif" font-size="14" fill="#444">\n{text}\n</g>\n</svg>\n')


def zoom(a, b, c, d):
    """Dashed zoom lines from points a, b to points c, d."""
    return ''.join(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 4"/>'
                   for p, q in ((a, c), (b, d)))


# ---------- fig 1: hierarchy ----------
cy = 85
b, tx = [], []
# 1. whole muscle (spindle with tendons)
b.append(f'<line x1="12" y1="{cy}" x2="40" y2="{cy}" stroke-width="4"/><line x1="190" y1="{cy}" x2="218" y2="{cy}" stroke-width="4"/>')
b.append(f'<path d="M40,{cy} C75,{cy - 55} 155,{cy - 55} 190,{cy} C155,{cy + 55} 75,{cy + 55} 40,{cy} Z" fill="#fff"/>')
for k in (-26, -13, 13, 26):
    b.append(f'<path d="M52,{cy} C85,{cy + k * 1.2} 145,{cy + k * 1.2} 178,{cy}" stroke="#bbb" stroke-width="1.5"/>')
b.append(f'<path d="M52,{cy} C85,{cy + 6} 145,{cy + 6} 178,{cy}" stroke="{ACC}" stroke-width="5"/>')
tx.append(f'<text x="115" y="{cy + 62}" text-anchor="middle" font-weight="600">muscle</text>')
# 2. fascicle
fx0, fx1 = 260, 400
b.append(zoom((115, cy + 3), (115, cy + 3), (fx0, cy - 28), (fx0, cy + 28)))
b.append(f'<rect x="{fx0}" y="{cy - 28}" width="{fx1 - fx0}" height="56" rx="20" fill="#fff"/>')
for k, yy in enumerate((cy - 16, cy - 5, cy + 6, cy + 17)):
    col = ACC if k == 2 else '#999'
    b.append(f'<rect x="{fx0 + 12}" y="{yy - 4}" width="{fx1 - fx0 - 24}" height="8" rx="4" stroke="{col}" stroke-width="{3 if k == 2 else 1.5}"/>')
tx.append(f'<text x="{(fx0 + fx1) / 2}" y="{cy + 62}" text-anchor="middle" font-weight="600">fascicle</text>')
# 3. muscle fibre
mx0, mx1 = 445, 585
b.append(zoom((fx1 - 12, cy + 2), (fx1 - 12, cy + 10), (mx0, cy - 18), (mx0, cy + 18)))
b.append(f'<rect x="{mx0}" y="{cy - 18}" width="{mx1 - mx0}" height="36" rx="14" fill="#fff"/>')
b.append(''.join(f'<line x1="{x}" y1="{cy - 14}" x2="{x}" y2="{cy + 14}" stroke="#ccc" stroke-width="2"/>' for x in range(mx0 + 14, mx1 - 8, 7)))
b.append(''.join(f'<ellipse cx="{x}" cy="{cy - 18}" rx="7" ry="3" fill="#888" stroke="none"/>' for x in (mx0 + 30, mx0 + 80, mx0 + 120)))
b.append(f'<rect x="{mx0}" y="{cy - 18}" width="{mx1 - mx0}" height="36" rx="14"/>')
tx.append(f'<text x="{(mx0 + mx1) / 2}" y="{cy + 62}" text-anchor="middle" font-weight="600">muscle fibre</text>')
# 4. myofibril with band pattern
yx0, yx1, P = 625, 755, 26
b.append(zoom((mx1 - 4, cy - 6), (mx1 - 4, cy + 6), (yx0, cy - 7), (yx0, cy + 7)))
b.append(f'<rect x="{yx0}" y="{cy - 7}" width="{yx1 - yx0}" height="14" rx="6" fill="#fff"/>')
for x in range(yx0 + 4, yx1 - P // 2, P):
    b.append(f'<rect x="{x + 6}" y="{cy - 6}" width="14" height="12" fill="#999" stroke="none"/>')
    b.append(f'<line x1="{x}" y1="{cy - 7}" x2="{x}" y2="{cy + 7}" stroke="#444" stroke-width="1.5"/>')
sx0 = yx0 + 4 + 2 * P                      # highlighted sarcomere: one period
b.append(f'<rect x="{sx0}" y="{cy - 10}" width="{P}" height="20" stroke="{ACC}" stroke-width="2.5"/>')
tx.append(f'<text x="{(yx0 + yx1) / 2}" y="{cy + 62}" text-anchor="middle" font-weight="600">myofibril</text>')

# 5. sarcomere detail
Z0, Z1, top, bot = 150, 610, 220, 370
M = (Z0 + Z1) / 2
b.append(zoom((sx0, cy + 10), (sx0 + P, cy + 10), (Z0, top - 6), (Z1, top - 6)))
b.append(f'<rect x="{Z0 - 30}" y="{top - 6}" width="{Z1 - Z0 + 60}" height="{bot - top + 12}" rx="12" stroke="#ddd" stroke-width="1.5"/>')
rows_actin = [top + 18, top + 58, top + 98, top + 138]
rows_myo = [top + 38, top + 78, top + 118]
for y in rows_actin:
    b.append(f'<line x1="{Z0}" y1="{y}" x2="{M - 30}" y2="{y}" stroke="{ACC}" stroke-width="4"/>')
    b.append(f'<line x1="{Z1}" y1="{y}" x2="{M + 30}" y2="{y}" stroke="{ACC}" stroke-width="4"/>')
for y in rows_myo:
    b.append(f'<line x1="{M - 130}" y1="{y}" x2="{M + 130}" y2="{y}" stroke="#444" stroke-width="8"/>')
    for x in range(int(M - 122), int(M + 125), 16):
        if abs(x - M) < 18:
            continue
        d = -1 if x < M else 1
        for s in (-1, 1):
            b.append(f'<line x1="{x}" y1="{y + 4 * s}" x2="{x + 6 * d}" y2="{y + 11 * s}" stroke="#444" stroke-width="2"/>')
b.append(f'<line x1="{Z0}" y1="{top}" x2="{Z0}" y2="{bot - 14}" stroke-width="5"/><line x1="{Z1}" y1="{top}" x2="{Z1}" y2="{bot - 14}" stroke-width="5"/>')
b.append(f'<line x1="{M}" y1="{top + 26}" x2="{M}" y2="{top + 130}" stroke="#999" stroke-width="1.5" stroke-dasharray="4 4"/>')
b.append(f'<line x1="{Z0 + 4}" y1="{bot + 18}" x2="{Z1 - 4}" y2="{bot + 18}" stroke-width="1.5" marker-start="url(#ag)" marker-end="url(#ag)"/>')
tx.append(f'<text x="{M}" y="{bot + 40}" text-anchor="middle" font-weight="600">sarcomere (≈ 2–2.5 µm)</text>')
tx.append(f'<text x="{Z0 - 38}" y="{top + 70}" text-anchor="end">Z-disc</text>')
tx.append(f'<text x="{Z1 + 38}" y="{top + 18 + 5}" fill="{ACC}" font-weight="600">actin</text>')
tx.append(f'<text x="{Z1 + 38}" y="{top + 41}" fill="{ACC}" font-size="12">(thin filament)</text>')
tx.append(f'<text x="{Z1 + 38}" y="{top + 82}" font-weight="600">myosin</text>')
tx.append(f'<text x="{Z1 + 38}" y="{top + 99}" font-size="12">(thick filament)</text>')
tx.append(f'<text x="{M}" y="{top + 150}" text-anchor="middle" fill="#888" font-size="12">M-line</text>')
b.append(f'<line x1="{Z0 - 36}" y1="{top + 66}" x2="{Z0 - 4}" y2="{top + 66}" stroke-width="1.2"/>')
b.append(f'<line x1="{Z1 + 34}" y1="{top + 18}" x2="{Z1 - 20}" y2="{top + 18}" stroke="{ACC}" stroke-width="1.2"/>')
b.append(f'<line x1="{Z1 + 34}" y1="{top + 78}" x2="{M + 134}" y2="{top + 78}" stroke-width="1.2"/>')
open(f'{DIR}/fig-1.svg', 'w').write(svg(780, 440, '\n'.join(b), '\n'.join(tx)))

# ---------- fig 2: fibre type mosaics ----------
def mosaic(cx, cy, R, share_I, seed):
    rnd = random.Random(seed)
    s = 15                                   # hexagon radius
    w, h = math.sqrt(3) * s, 1.5 * s
    cells = [(cx + i * w + (w / 2 if j % 2 else 0), cy + j * h) for j in range(-12, 13) for i in range(-12, 13)]
    cells = [(x, y) for x, y in cells if math.hypot(x - cx, y - cy) <= R - s * 0.9]
    slow = set(rnd.sample(range(len(cells)), round(share_I * len(cells))))   # exact share of type I
    out = []
    for n, (x, y) in enumerate(cells):
        sc = 0.86 if n in slow else 0.97     # type II drawn a little larger
        pts = ' '.join(f'{x + sc * s * math.cos(math.radians(60 * k + 30)):.1f},'
                       f'{y + sc * s * math.sin(math.radians(60 * k + 30)):.1f}' for k in range(6))
        out.append(f'<polygon points="{pts}" fill="{"#c8c8c8" if n in slow else ACC}" stroke="#fff" stroke-width="1.5"/>')
    return ''.join(out) + f'<circle cx="{cx}" cy="{cy}" r="{R}" stroke="#444" stroke-width="2.5"/>'


R = 120
b2 = mosaic(160, 150, R, 0.8, 3) + mosaic(500, 150, R, 0.25, 7)
t2 = (f'<text x="160" y="300" text-anchor="middle" font-weight="600">endurance athlete</text>'
      f'<text x="160" y="318" text-anchor="middle" fill="#888" font-size="13">≈ 80 % type I</text>'
      f'<text x="500" y="300" text-anchor="middle" font-weight="600">sprinter</text>'
      f'<text x="500" y="318" text-anchor="middle" fill="#888" font-size="13">≈ 25 % type I</text>'
      f'<rect x="640" y="110" width="16" height="16" fill="#c8c8c8" stroke="none"/><text x="664" y="123">type I (slow)</text>'
      f'<rect x="640" y="140" width="16" height="16" fill="{ACC}" stroke="none"/><text x="664" y="153">type II (fast)</text>')
open(f'{DIR}/fig-2.svg', 'w').write(svg(770, 335, b2, t2))
print('done')
