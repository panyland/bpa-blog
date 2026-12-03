"""Figures for 'The three energy systems'.
Run from the repo root: python3 tools/fig_energy.py
  -> posts/the-three-energy-systems/fig-1.svg  (ATP cycle: uses split ATP, the three systems rebuild it;
     bars show each system's relative maximal rate)
  -> posts/the-three-energy-systems/fig-2.svg  (pathways in a muscle cell: glycolysis, lactate,
     beta-oxidation, citric acid cycle, electron transport chain)
  -> posts/the-three-energy-systems/fig-3.svg  (relative contribution of the three systems to all-out
     efforts of different durations; approximate textbook values, log time axis)"""
import math

DIR = 'posts/the-three-energy-systems/'
ACC = '#c08a45'
ACCL = '#f1dcbc'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, italic=False):
    w = f' font-weight="{weight}"' if weight else ''
    i = ' font-style="italic"' if italic else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{i}>{s}</text>'


def arrow(d, col=G, w=2, mk='ag'):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


PI = 'P<tspan font-size="70%" dy="3">i</tspan>'


def fig1():
    o = []
    # ATP and ADP + Pi
    o.append(txt(205, 186, 'ATP', 26, G, 'middle', 700))
    o.append(txt(515, 186, f'ADP + {PI}', 22, G, 'middle', 600))
    # upper arc: ATP is split
    o.append(arrow('M245,160 C305,100 415,100 470,155', G, 2.4))
    o.append(txt(360, 132, 'energy released', 12, '#777', 'middle', italic=True))
    uses = [(185, 'Cross-bridges'), (360, 'Calcium pump'), (535, 'Sodium-potassium pump')]
    starts = [(300, 120), (360, 108), (420, 120)]
    for (ux, lab), (sx, sy) in zip(uses, starts):
        o.append(arrow(f'M{sx},{sy} L{ux + (sx - ux) * 0.25:.0f},62', G, 1.6))
        o.append(txt(ux, 50, lab, 13, G, 'middle', 600))
    # lower arc: ATP is rebuilt
    o.append(arrow('M470,205 C415,262 305,262 248,210', ACC, 2.4, 'aa'))
    o.append(txt(360, 236, 'ATP rebuilt', 12, ACC, 'middle', italic=True))
    systems = [(170, 'Phosphocreatine', 1.0, 'lasts seconds'),
               (360, 'Glycolysis', 0.5, 'lasts 1–2 minutes'),
               (550, 'Oxidative metabolism', 0.27, 'lasts hours')]
    ends = [(305, 254), (360, 260), (415, 254)]
    for (bx, name, rate, lasts), (ex, ey) in zip(systems, ends):
        o.append(arrow(f'M{bx + (ex - bx) * 0.3:.0f},296 L{ex},{ey + 8}', ACC, 1.5 + 5 * rate, 'aa'))
        o.append(f'<rect x="{bx - 88}" y="298" width="176" height="86" rx="10" fill="#fff" stroke="{G}" stroke-width="1.8"/>')
        o.append(txt(bx, 320, name, 14, G, 'middle', 700))
        o.append(txt(bx - 76, 344, 'max rate', 11, '#777'))
        o.append(f'<rect x="{bx - 22}" y="335" width="96" height="11" fill="#eee"/>')
        o.append(f'<rect x="{bx - 22}" y="335" width="{96 * rate:.0f}" height="11" fill="{ACC}"/>')
        o.append(txt(bx, 371, lasts, 12, G, 'middle'))
    write('fig-1.svg', 720, 400, '\n'.join(o) + '\n')


def fig2():
    o = []
    W, H = 760, 450
    # cell
    o.append(f'<rect x="30" y="56" width="700" height="350" rx="30" fill="#fafafa" stroke="{G}" stroke-width="2.4"/>')
    o.append(txt(50, 84, 'Muscle cell (cytoplasm)', 13, '#777', italic=True))
    # mitochondrion: outer and folded inner membrane
    cx, cy, rx, ry = 485, 245, 215, 128
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{ACCL}" fill-opacity="0.6" stroke="{ACC}" stroke-width="2.4"/>')
    pts = []
    for k in range(361):
        a = math.radians(k)
        r = 1 - 0.05 * (1 + math.cos(14 * a))
        pts.append(f'{cx + (rx - 14) * r * math.cos(a):.1f},{cy + (ry - 14) * r * math.sin(a):.1f}')
    o.append(f'<path d="M{" L".join(pts)} z" fill="#fff" fill-opacity="0.55" stroke="{ACC}" stroke-width="1.3"/>')
    o.append(txt(cx, cy + ry - 20, 'Mitochondrion', 13, ACC, 'middle', 700))
    # glucose, glycogen, glycolysis
    o.append(txt(195, 30, 'Glucose (blood)', 13, G, 'middle', 600))
    o.append(arrow('M230,38 L230,105 C230,130 200,150 172,160', G, 2))
    o.append(txt(120, 130, 'Glycogen', 14, G, 'middle', 700))
    o.append(arrow('M120,140 L140,160', G, 2))
    o.append(arrow('M150,168 L150,278', G, 3))
    o.append(txt(140, 215, 'Glycolysis', 14, ACC, 'end', 700))
    o.append(txt(140, 233, '2–3 ATP', 12, G, 'end'))
    o.append(txt(150, 300, 'Pyruvate', 14, G, 'middle', 700))
    # lactate
    o.append(f'<path d="M150,310 L150,352" stroke="{G}" stroke-width="2" marker-end="url(#ag)" marker-start="url(#ag)" fill="none"/>')
    o.append(txt(162, 336, 'NADH → NAD⁺', 11, '#777'))
    o.append(txt(150, 378, 'Lactate', 14, G, 'middle', 700))
    # fatty acids
    o.append(txt(365, 20, 'Fatty acids', 13, G, 'middle', 600))
    o.append(txt(365, 35, '(blood, fat stores)', 11, '#777', 'middle'))
    o.append(arrow('M365,42 L365,222', G, 2))
    o.append(txt(374, 180, 'β-oxidation', 12, ACC, 'start', 600))
    # pyruvate into mitochondrion
    o.append(arrow('M192,294 C250,290 300,262 336,248', G, 2))
    o.append(txt(365, 248, 'Acetyl-CoA', 13, G, 'middle', 700))
    # citric acid cycle
    ccx, ccy, cr = 470, 290, 42
    a0, a1 = math.radians(-55), math.radians(-125)
    o.append(f'<path d="M{ccx + cr * math.cos(a0):.1f},{ccy + cr * math.sin(a0):.1f} A{cr},{cr} 0 1 1 '
             f'{ccx + cr * math.cos(a1):.1f},{ccy + cr * math.sin(a1):.1f}" '
             f'fill="none" stroke="{ACC}" stroke-width="2.4" marker-end="url(#aa)"/>')
    o.append(txt(ccx, ccy - 3, 'Citric acid', 12, G, 'middle', 600))
    o.append(txt(ccx, ccy + 12, 'cycle', 12, G, 'middle', 600))
    o.append(arrow('M395,258 L424,272', G, 2))
    # CO2 out
    o.append(arrow(f'M{ccx},{ccy - cr - 4} L{ccx},40', '#888', 1.8))
    o.append(txt(ccx + 8, 36, 'CO₂', 13, G, 'start', 600))
    # electron transport chain
    o.append(f'<rect x="578" y="190" width="22" height="120" rx="4" fill="{ACC}"/>')
    o.append(txt(589, 165, 'Electron', 11, G, 'middle', 600))
    o.append(txt(589, 178, 'transport chain', 11, G, 'middle', 600))
    o.append(arrow(f'M{ccx + cr + 4},{ccy - 8} L570,258', G, 2))
    o.append(txt(528, 246, 'NADH, FADH₂', 11, '#777', 'middle'))
    # O2 in, H2O, ATP
    o.append(txt(589, 438, 'O₂', 14, G, 'middle', 700))
    o.append(arrow('M589,422 L589,318', G, 2))
    o.append(txt(581, 395, 'H₂O ←', 11, '#777', 'end'))
    o.append(arrow('M606,250 L636,250', ACC, 3, 'aa'))
    o.append(txt(642, 255, 'ATP', 15, ACC, 'start', 700))
    write('fig-2.svg', W, H, '\n'.join(o) + '\n')


# approximate share (%) of total ATP over an all-out effort of the given duration (s): PCr, glycolysis, oxidative
DATA = [(2, 70, 27, 3), (5, 55, 41, 4), (10, 47, 47, 6), (20, 32, 50, 18), (30, 25, 48, 27),
        (60, 16, 39, 45), (90, 12, 32, 56), (120, 10, 27, 63), (240, 5, 16, 79), (600, 2, 8, 90)]


def interp(t):
    lt = math.log(t)
    for a, b in zip(DATA, DATA[1:]):
        if a[0] <= t <= b[0]:
            f = (lt - math.log(a[0])) / (math.log(b[0]) - math.log(a[0]))
            return [a[i] + f * (b[i] - a[i]) for i in (1, 2, 3)]
    return list(DATA[-1][1:])


def fig3():
    o = []
    X0, X1, Y0, Y1 = 80, 690, 360, 60
    t0, t1 = 2, 600
    X = lambda t: X0 + (math.log(t) - math.log(t0)) / (math.log(t1) - math.log(t0)) * (X1 - X0)
    Y = lambda p: Y0 - p / 100 * (Y0 - Y1)
    n = 200
    ts = [math.exp(math.log(t0) + k / n * (math.log(t1) - math.log(t0))) for k in range(n + 1)]
    raw = [interp(t) for t in ts]
    # light smoothing of the piecewise-linear curves
    sm = []
    for k in range(n + 1):
        win = raw[max(0, k - 10):k + 11]
        sm.append([sum(v[i] for v in win) / len(win) for i in range(3)])
    sm = [[v[0], v[1], 100 - v[0] - v[1]] for v in sm]
    c1 = [Y(v[0]) for v in sm]
    c2 = [Y(v[0] + v[1]) for v in sm]
    xs = [X(t) for t in ts]
    line = lambda ys: ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))
    rline = lambda ys: ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(reversed(xs), reversed(ys)))
    o.append(f'<path d="M{X0},{Y0} L{line(c1)} L{X1},{Y0} z" fill="{ACC}"/>')
    o.append(f'<path d="M{line(c1)} L{rline(c2)} z" fill="{ACCL}"/>')
    o.append(f'<path d="M{line(c2)} L{X1},{Y1} L{X0},{Y1} z" fill="#e6e6e6"/>')
    o.append(f'<path d="M{line(c1)}" fill="none" stroke="{G}" stroke-width="1.4"/>')
    o.append(f'<path d="M{line(c2)}" fill="none" stroke="{G}" stroke-width="1.4"/>')
    # area labels
    o.append(txt(X(3.2), Y(30), 'Phosphocreatine', 14, '#fff', 'start', 700))
    o.append(txt(X(28), Y(57), 'Glycolysis', 14, G, 'middle', 700))
    o.append(txt(X(200), Y(55), 'Oxidative metabolism', 14, G, 'middle', 700))
    # equal share of aerobic and anaerobic
    xe = X(75)
    o.append(f'<line x1="{xe:.1f}" y1="{Y1}" x2="{xe:.1f}" y2="{Y0}" stroke="{G}" stroke-width="1.3" stroke-dasharray="5 4"/>')
    o.append(txt(xe + 6, Y(94), 'aerobic = anaerobic', 11, G, 'start', italic=True))
    # axes
    o.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" fill="none" stroke="{G}" stroke-width="1.8"/>')
    for p in (0, 25, 50, 75, 100):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(p):.1f}" x2="{X0}" y2="{Y(p):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(p) + 4, str(p), 12, G, 'end'))
    o.append(f'<text transform="translate(30,{(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" {FONT} font-size="13" fill="{G}">Share of ATP production (%)</text>')
    for t, lab in ((2, '2 s'), (5, '5 s'), (10, '10 s'), (30, '30 s'), (60, '1 min'), (120, '2 min'), (300, '5 min'), (600, '10 min')):
        o.append(f'<line x1="{X(t):.1f}" y1="{Y0}" x2="{X(t):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(t), Y0 + 20, lab, 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, Y0 + 44, 'Duration of an all-out effort (log scale)', 13, G, 'middle'))
    # events
    for t, lab in ((10, '100 m'), (45, '400 m'), (105, '800 m'), (215, '1500 m')):
        o.append(f'<line x1="{X(t):.1f}" y1="{Y1 - 6}" x2="{X(t):.1f}" y2="{Y1}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(t), Y1 - 12, lab, 12, G, 'middle', 600))
    write('fig-3.svg', 720, 420, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
