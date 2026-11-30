"""Figures for "Bone as living tissue".
Run from the repo root: python3 tools/fig_bone.py  ->  posts/bone-as-living-tissue/fig-1.svg (load types)"""

DIR = 'posts/bone-as-living-tissue'
ACC = '#6f9ccc'
DEFS = f'''<defs>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>
</defs>'''


def svg(w, h, body, text, extra=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{DEFS}{extra}\n'
            f'<rect width="{w}" height="{h}" fill="#fff"/>\n'
            f'<g fill="none" stroke="#444" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">\n{body}\n</g>\n'
            f'<g font-family="Open Sans, sans-serif" font-size="15" fill="#444">\n{text}\n</g>\n</svg>\n')


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ACC}" stroke-width="4" marker-end="url(#aa)"/>'


# ---------- fig 1: load types ----------
W, H = 700, 290
PW = W / 5
top, bot, hw = 70, 210, 16           # bone shaft top/bottom y, half width
panels = []


def shaft(cx, d=None):
    return d or f'<rect x="{cx - hw}" y="{top}" width="{2 * hw}" height="{bot - top}" rx="8" fill="#fff"/>'


# compression
cx = PW * 0.5
panels.append((cx, 'compression', shaft(cx) + arrow(cx, top - 50, cx, top - 8) + arrow(cx, bot + 50, cx, bot + 8)))
# tension
cx = PW * 1.5
panels.append((cx, 'tension', shaft(cx) + arrow(cx, top - 6, cx, top - 48) + arrow(cx, bot + 6, cx, bot + 48)))
# bending: curved shaft, three-point load
cx = PW * 2.5
bow = 18
bend = (f'<path d="M{cx - hw},{top} Q{cx - hw + 2 * bow},{(top + bot) / 2} {cx - hw},{bot} '
        f'L{cx + hw},{bot} Q{cx + hw + 2 * bow},{(top + bot) / 2} {cx + hw},{top} Z" fill="#fff"/>')
bend += arrow(cx - hw + bow - 44, (top + bot) / 2, cx - hw + bow - 4, (top + bot) / 2)
bend += arrow(cx + hw + 40, top + 8, cx + hw + 6, top + 8) + arrow(cx + hw + 40, bot - 8, cx + hw + 6, bot - 8)
panels.append((cx, 'bending', bend))
# torsion: shaft with twist line and opposite curved arrows
cx = PW * 3.5
tor = shaft(cx)
tor += (f'<path d="M{cx - hw},{top + 22} C{cx - 4},{top + 40} {cx + 4},{bot - 40} {cx + hw},{bot - 22}" '
        f'stroke="#999" stroke-width="2" stroke-dasharray="5 4"/>')
tor += (f'<path d="M{cx - 30},{top - 18} A30,10 0 1 0 {cx + 30},{top - 18}" stroke="{ACC}" stroke-width="4" marker-end="url(#aa)"/>')
tor += (f'<path d="M{cx + 30},{bot + 18} A30,10 0 1 0 {cx - 30},{bot + 18}" stroke="{ACC}" stroke-width="4" marker-end="url(#aa)"/>')
panels.append((cx, 'torsion', tor))
# shear: block sheared into a parallelogram
cx = PW * 4.5
sh = 14
shear = (f'<path d="M{cx - hw - sh},{top} L{cx + hw - sh},{top} L{cx + hw + sh},{bot} L{cx - hw + sh},{bot} Z" fill="#fff"/>'
         f'<rect x="{cx - hw}" y="{top}" width="{2 * hw}" height="{bot - top}" rx="8" stroke="#bbb" stroke-width="2" stroke-dasharray="5 5"/>')
shear += arrow(cx + 36, top - 14, cx - 30, top - 14) + arrow(cx - 36, bot + 14, cx + 30, bot + 14)
panels.append((cx, 'shear', shear))

b1 = '\n'.join(p for _, _, p in panels)
t1 = '\n'.join(f'<text x="{cx:.0f}" y="{H - 14}" text-anchor="middle" font-weight="600">{n}</text>' for cx, n, _ in panels)
t1 += (f'\n<text x="{PW * 2.5 - hw + bow - 8:.0f}" y="{(top + bot) / 2 + 28}" text-anchor="end" font-size="12" fill="#888">compression</text>'
       f'<text x="{PW * 2.5 + hw + bow + 8:.0f}" y="{(top + bot) / 2 + 5}" font-size="12" fill="#888">tension</text>')
open(f'{DIR}/fig-1.svg', 'w').write(svg(W, H, b1, t1))

print('done')
