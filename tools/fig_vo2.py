"""Figures for 'Maximal oxygen uptake: what limits it?'.
Run from the repo root: python3 tools/fig_vo2.py
  -> posts/maximal-oxygen-uptake-what-limits-it/fig-1.svg  (Fick principle at max: untrained 195 x 105 ml = 20.5 l/min,
     x 160 ml/l = 3.3 l/min; elite 190 x 190 ml = 36 l/min, x 175 ml/l = 6.3 l/min; values from the text)
  -> posts/maximal-oxygen-uptake-what-limits-it/fig-2.svg  (convection-diffusion diagram: VO2 against venous PO2.
     Convective curve Q (Ca - Cv(Pv)), Ca = 200 ml/l, Hill curve n = 2.7, P50 = 33 mmHg (exercising muscle),
     Q = 25 l/min; diffusion line VO2 = k Pv with k chosen so they cross at Pv = 20 mmHg.
     Shifted: Q + 30 %, k + 50 %. Schematic.)"""
import math

DIR = 'posts/maximal-oxygen-uptake-what-limits-it/'
ACC = '#b8648a'
ACCL = '#f3d7e3'
G = '#444'
GL = '#bbb'
FONT = 'font-family="Open Sans, sans-serif"'


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def fig1():
    o = []
    U, E = '#9a9a9a', ACC
    rows = [
        [('Heart rate', 'beats/min', 195, 190, 220, '{:.0f}'), '×',
         ('Stroke volume', 'ml', 105, 190, 220, '{:.0f}'), '=',
         ('Cardiac output', 'l/min', 20.5, 36.1, 40, '{:.1f}')],
        [('Cardiac output', 'l/min', 20.5, 36.1, 40, '{:.1f}'), '×',
         ('O₂ extracted', 'ml per litre of blood', 160, 175, 220, '{:.0f}'), '=',
         ('Max. O₂ uptake', 'l/min', 3.3, 6.3, 7, '{:.1f}')],
    ]
    PW, GAP, X0 = 150, 70, 40
    ph = 150
    for r, row in enumerate(rows):
        top = 60 + r * (ph + 110)
        base = top + ph
        k = 0
        for item in row:
            if isinstance(item, str):
                x = X0 + k * (PW + GAP) - GAP / 2
                o.append(txt(x, top + ph / 2 + 10, item, 28, G, 'middle', 600))
                continue
            name, unit, u, e, hi, fmt = item
            x = X0 + k * (PW + GAP)
            bw = 46
            for j, (v, col) in enumerate(((u, U), (e, E))):
                bx = x + 22 + j * (bw + 14)
                h = v / hi * ph
                o.append(f'<rect x="{bx:.1f}" y="{base - h:.1f}" width="{bw}" height="{h:.1f}" fill="{col}"/>')
                o.append(txt(bx + bw / 2, base - h - 6, fmt.format(v), 13, col, 'middle', 700))
            o.append(line(x + 10, base, x + PW - 10, base, G, 1.6))
            last = k == 2 and r == 1
            o.append(txt(x + PW / 2, base + 22, name, 13, ACC if last else G, 'middle', 700))
            o.append(txt(x + PW / 2, base + 38, unit, 11, '#777', 'middle'))
            k += 1
    # legend
    o.append(f'<rect x="230" y="16" width="14" height="14" fill="{U}"/>')
    o.append(txt(250, 28, 'untrained', 13, G, 'start', 600))
    o.append(f'<rect x="360" y="16" width="14" height="14" fill="{E}"/>')
    o.append(txt(380, 28, 'elite endurance athlete', 13, G, 'start', 600))
    write('fig-1.svg', 720, 530, '\n'.join(o) + '\n')


def sat(p, p50=33.0, n=2.7):
    return p ** n / (p ** n + p50 ** n) if p > 0 else 0.0


def fig2():
    o = []
    CA, PA = 200.0, 100.0
    conv = lambda q, p: q * (CA * sat(PA) - CA * sat(p)) / 1000      # l/min
    Q0 = 25.0
    P0 = 20.0
    k0 = conv(Q0, P0) / P0
    X0, X1, Y1, Y0 = 90, 600, 30, 380
    pmax, vmax = 100, 6.5
    X = lambda p: X0 + p / pmax * (X1 - X0)
    Y = lambda v: Y0 - v / vmax * (Y0 - Y1)

    def cross(q, k):
        lo, hi = 0.1, 99.0
        for _ in range(60):
            m = (lo + hi) / 2
            if conv(q, m) > k * m:
                lo = m
            else:
                hi = m
        return lo, k * lo

    ps = [i * 0.5 for i in range(int(pmax / 0.5) + 1)]
    clip = lambda pts: [(x, y) for x, y in pts if y >= Y1 - 1]
    # shifted versions (dashed)
    o.append(f'<path d="{path(clip([(X(p), Y(conv(Q0 * 1.3, p))) for p in ps]))}" fill="none" stroke="{G}" '
             f'stroke-width="2" stroke-dasharray="7 5"/>')
    pe = min(pmax, vmax / (k0 * 1.5))
    o.append(line(X(0), Y(0), X(pe), Y(k0 * 1.5 * pe), ACC, 2, ' stroke-dasharray="7 5"'))
    # baseline curves
    o.append(f'<path d="{path(clip([(X(p), Y(conv(Q0, p))) for p in ps]))}" fill="none" stroke="{G}" stroke-width="3"/>')
    pe = min(pmax, vmax / k0)
    o.append(line(X(0), Y(0), X(pe), Y(k0 * pe), ACC, 3))
    # crossing points
    pts = [(cross(Q0, k0), 'A', G), (cross(Q0 * 1.3, k0), 'B', G), (cross(Q0, k0 * 1.5), 'C', ACC)]
    for (p, v), lab, col in pts:
        o.append(f'<circle cx="{X(p):.1f}" cy="{Y(v):.1f}" r="6" fill="#fff" stroke="{G}" stroke-width="2.5"/>')
        dx, dy = {'A': (10, 18), 'B': (10, -6), 'C': (-11, 5)}[lab]
        o.append(txt(X(p) + dx, Y(v) + dy, lab, 14, col, 'start' if dx > 0 else 'end', 700))
    va = pts[0][0][1]
    o.append(line(X0, Y(va), X(pts[0][0][0]), Y(va), GL, 1.3, ' stroke-dasharray="3 3"'))
    # axes
    o.append(line(X0, Y0, X1, Y0, G, 1.8))
    o.append(line(X0, Y0, X0, Y1, G, 1.8))
    for p in range(0, 101, 20):
        o.append(line(X(p), Y0, X(p), Y0 + 5, G, 1.5))
        o.append(txt(X(p), Y0 + 20, str(p), 12, G, 'middle'))
    for v in range(0, 7, 2):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(txt((X0 + X1) / 2, Y0 + 44, 'oxygen pressure in the venous blood leaving the muscle (mmHg)', 12, G, 'middle', 700))
    o.append(txt(X0 - 45, (Y0 + Y1) / 2, 'oxygen uptake (l/min)', 12, G, 'middle', 700, rot=-90))
    # curve labels
    o.append(line(X(54), Y(1.72), X(40.5), Y(conv(Q0, 40.5)), '#999', 1.2))
    o.append(txt(X(55), Y(1.7), 'convective delivery', 13, G, 'start', 700))
    o.append(txt(X(55), Y(1.7) + 16, 'Fick principle', 12, '#777'))
    o.append(txt(X(33), Y(k0 * 30.5) + 2, 'diffusion', 13, ACC, 'start', 700))
    o.append(txt(X(33), Y(k0 * 30.5) + 18, 'Fick\'s law', 12, '#777'))
    # legend
    lx, ly = 630, 70
    o.append(txt(lx, ly, 'A', 13, G, 'start', 700))
    o.append(txt(lx + 16, ly, 'maximal oxygen uptake', 12, G))
    o.append(txt(lx, ly + 34, 'B', 13, G, 'start', 700))
    o.append(txt(lx + 16, ly + 34, 'cardiac output', 12, G))
    o.append(txt(lx + 16, ly + 50, '30 % higher', 12, '#777'))
    o.append(txt(lx, ly + 84, 'C', 13, ACC, 'start', 700))
    o.append(txt(lx + 16, ly + 84, 'diffusing capacity', 12, G))
    o.append(txt(lx + 16, ly + 100, '50 % higher', 12, '#777'))
    for lab, (p, v) in zip('ABC', [q for q, _, _ in pts]):
        print(lab, f'Pv {p:.1f} mmHg, VO2 {v:.2f} l/min')
    write('fig-2.svg', 790, 440, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
