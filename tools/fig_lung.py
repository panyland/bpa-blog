"""Figures for 'Lung function and breathing'.
Run from the repo root: python3 tools/fig_lung.py
  -> posts/lung-function-and-breathing/fig-1.svg  (spirogram with lung volumes and capacities)
  -> posts/lung-function-and-breathing/fig-2.svg  (gas exchange between an alveolus and a lung capillary)
  -> posts/lung-function-and-breathing/fig-3.svg  (ventilation at the onset and end of constant-intensity exercise;
     schematic: immediate jump, exponential rise to steady state, fast drop and slow recovery)"""
import math

DIR = 'posts/lung-function-and-breathing/'
ACC = '#b8648a'
ACCL = '#f3d7e3'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.5" markerHeight="3.5" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, italic=False):
    w = f' font-weight="{weight}"' if weight else ''
    i = ' font-style="italic"' if italic else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{i}>{s}</text>'


def ylabel(x, y, s):
    return f'<text transform="translate({x},{y}) rotate(-90)" text-anchor="middle" {FONT} font-size="13" fill="{G}">{s}</text>'


def arrow(d, col=G, w=2, mk='ag'):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def ease(keys, t):
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if ta <= t <= tb:
            f = (t - ta) / (tb - ta)
            return va + (vb - va) * (1 - math.cos(math.pi * f)) / 2
    return keys[-1][1]


def bracket(x, ya, yb, label, sub=None, col=G):
    o = [f'<path d="M{x - 6},{ya:.1f} L{x},{ya:.1f} L{x},{yb:.1f} L{x - 6},{yb:.1f}" fill="none" stroke="{col}" stroke-width="1.6"/>']
    ym = (ya + yb) / 2
    o.append(txt(x + 6, ym + (4 if not sub else -2), label, 12, col, 'start', 700))
    if sub:
        o.append(txt(x + 6, ym + 12, sub, 10, '#777'))
    return ''.join(o)


def fig1():
    o = []
    X0, X1, Y0, Y1 = 70, 470, 360, 40
    tmax, vmax = 26, 6.5
    X = lambda t: X0 + t / tmax * (X1 - X0)
    Y = lambda v: Y0 - v / vmax * (Y0 - Y1)
    TLC, IN, FRC, RV = 6.0, 3.0, 2.5, 1.2
    keys = [(0, FRC), (2, IN), (4, FRC), (6, IN), (8, FRC), (10, IN), (12, FRC),
            (15, TLC), (19.5, RV), (22, FRC), (24, IN), (26, FRC)]
    for v in (TLC, IN, FRC, RV):
        o.append(f'<line x1="{X0}" y1="{Y(v):.1f}" x2="700" y2="{Y(v):.1f}" stroke="#bbb" stroke-width="1" stroke-dasharray="3 3"/>')
    ts = [k * 0.05 for k in range(int(tmax / 0.05) + 1)]
    o.append(f'<path d="{path([(X(t), Y(ease(keys, t))) for t in ts])}" fill="none" stroke="{ACC}" stroke-width="2.6"/>')
    o.append(txt(X(6), Y(IN) - 14, 'quiet breathing', 11, '#777', 'middle', italic=True))
    o.append(txt(X(15), Y(TLC) - 10, 'maximal breath in', 11, '#777', 'middle', italic=True))
    o.append(txt(X(19.5), Y(RV) + 20, 'maximal breath out', 11, '#777', 'middle', italic=True))
    # brackets
    o.append(bracket(505, Y(TLC), Y(IN), 'IRV', 'inspiratory reserve'))
    o.append(bracket(505, Y(IN), Y(FRC), 'V<tspan font-size="70%" dy="3">T</tspan>', None, ACC))
    o.append(bracket(505, Y(FRC), Y(RV), 'ERV', 'expiratory reserve'))
    o.append(bracket(505, Y(RV), Y(0), 'RV', 'residual volume'))
    o.append(bracket(625, Y(TLC), Y(RV), 'VC', 'vital capacity'))
    o.append(bracket(715, Y(TLC), Y(0), 'TLC', None))
    o.append(txt(721, Y(3) + 18, 'total lung', 10, '#777'))
    o.append(txt(721, Y(3) + 30, 'capacity', 10, '#777'))
    # axes
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{G}" stroke-width="1.8"/>')
    for v in range(0, 7):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(v):.1f}" x2="{X0}" y2="{Y(v):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(ylabel(30, (Y0 + Y1) / 2, 'Lung volume (l)'))
    o.append(txt((X0 + X1) / 2, Y0 + 24, 'Time', 13, G, 'middle'))
    write('fig-1.svg', 790, 395, '\n'.join(o) + '\n')


def mix(c1, c2, f):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * f):02x}' for x, y in zip(a, b))


def fig2():
    o = []
    cx, cy, rx, ry = 360, 175, 175, 100
    # airway
    o.append(f'<path d="M340,10 L340,82 M380,10 L380,82" stroke="{G}" stroke-width="2.4"/>')
    o.append(arrow('M360,14 L360,60', G, 2))
    o.append(txt(392, 32, 'Air: PO₂ ≈ 160 mmHg', 12, G, 'start', 600))
    # alveolus
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fafafa" stroke="{G}" stroke-width="2.4"/>')
    o.append(f'<rect x="341" y="70" width="38" height="16" fill="#fafafa"/>')
    o.append(txt(cx, 120, 'Alveolar air', 14, G, 'middle', 700))
    o.append(txt(cx, 140, 'PO₂ ≈ 100 mmHg', 12, G, 'middle'))
    o.append(txt(cx, 156, 'PCO₂ ≈ 40 mmHg', 12, G, 'middle'))
    # capillary
    yt, yb = 282, 328
    o.append(f'<rect x="40" y="{yt}" width="640" height="{yb - yt}" rx="23" fill="{ACCL}" fill-opacity="0.45" stroke="{ACC}" stroke-width="2"/>')
    for k in range(14):
        x = 70 + k * 44
        f = min(1, max(0, (x - 70) / 190))
        o.append(f'<ellipse cx="{x}" cy="{(yt + yb) / 2}" rx="15" ry="9" fill="{mix("#9a9a9a", ACC, f)}"/>')
    o.append(arrow(f'M50,{yt - 12} L140,{yt - 12}', G, 1.6))
    o.append(txt(150, yt - 8, 'blood flow', 11, '#777', 'start', italic=True))
    # gas arrows
    for x in (300, 335):
        o.append(arrow(f'M{x},215 L{x},{(yt + yb) / 2 - 10}', ACC, 3, 'aa'))
    o.append(txt(292, 240, 'O₂', 14, ACC, 'end', 700))
    for x in (390, 425):
        o.append(arrow(f'M{x},{(yt + yb) / 2 - 12} L{x},214', G, 3))
    o.append(txt(433, 240, 'CO₂', 14, G, 'start', 700))
    o.append(txt(520, 268, 'barrier &lt; 1 µm', 11, '#777', 'start', italic=True))
    # ends
    o.append(txt(40, yb + 24, 'From the body', 12, G, 'start', 700))
    o.append(txt(40, yb + 40, 'PO₂ ≈ 40, PCO₂ ≈ 46', 11, G))
    o.append(txt(680, yb + 24, 'To the body', 12, ACC, 'end', 700))
    o.append(txt(680, yb + 40, 'PO₂ ≈ 100, PCO₂ ≈ 40', 11, G, 'end'))
    o.append(f'<path d="M70,{yb + 52} L260,{yb + 52}" stroke="{G}" stroke-width="1.2" marker-end="url(#ag)"/>')
    o.append(txt(270, yb + 56, 'equilibrium reached within about a third of the capillary at rest', 11, '#777', 'start', italic=True))
    write('fig-2.svg', 720, 400, '\n'.join(o) + '\n')


def fig3():
    o = []
    X0, X1, Y0, Y1 = 80, 680, 320, 50
    t0, t1, vmax = -3.5, 12, 60
    X = lambda t: X0 + (t - t0) / (t1 - t0) * (X1 - X0)
    Y = lambda v: Y0 - v / vmax * (Y0 - Y1)
    rest, jump, ss, tend = 8, 24, 50, 6

    def ve(t):
        if t < 0:
            return rest
        if t <= tend:
            v = rest + (jump - rest) * (1 - math.exp(-t / 0.05))
            if t > 0.3:
                v += (ss - jump) * (1 - math.exp(-(t - 0.3) / 0.9))
            return v
        v_end = ve(tend)
        d = t - tend
        fast = (v_end - 30) * math.exp(-d / 0.05)
        return rest + (30 - rest) * math.exp(-d / 1.6) + fast

    ts = [t0 + k * 0.01 for k in range(int((t1 - t0) / 0.01) + 1)]
    o.append(f'<path d="{path([(X(t), Y(ve(t))) for t in ts])}" fill="none" stroke="{ACC}" stroke-width="2.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y(rest):.1f}" x2="{X1}" y2="{Y(rest):.1f}" stroke="#bbb" stroke-width="1" stroke-dasharray="3 3"/>')
    # labels
    o.append(txt(X(-0.15), Y(jump) - 4, 'immediate rise', 12, G, 'end', 700))
    o.append(txt(X(-0.15), Y(jump) + 11, 'central command,', 11, G, 'end'))
    o.append(txt(X(-0.15), Y(jump) + 24, 'muscle feedback', 11, G, 'end'))
    o.append(txt(X(1.6), Y(36), 'slower rise', 12, G, 'start', 700))
    o.append(txt(X(1.6), Y(36) + 15, 'matching metabolism', 11, G))
    o.append(txt(X(4.2), Y(ss) - 10, 'steady state', 12, G, 'middle', 700))
    o.append(txt(X(6.25), Y(30) - 2, 'fast drop', 12, G, 'start', 700))
    o.append(txt(X(8.3), Y(18), 'slow return to rest', 12, G, 'start', 700))
    o.append(txt(X(-2.6), Y(rest) - 8, 'rest', 12, '#777', 'middle', italic=True))
    # exercise bar
    o.append(f'<rect x="{X(0):.1f}" y="{Y0 + 30}" width="{X(tend) - X(0):.1f}" height="8" fill="{G}"/>')
    o.append(txt((X(0) + X(tend)) / 2, Y0 + 54, 'constant-intensity exercise', 12, G, 'middle', 600))
    # axes
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{G}" stroke-width="1.8"/>')
    for v in range(0, 61, 20):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(v):.1f}" x2="{X0}" y2="{Y(v):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(ylabel(36, (Y0 + Y1) / 2, 'Ventilation (l/min)'))
    for t in range(0, 11, 2):
        o.append(f'<line x1="{X(t):.1f}" y1="{Y0}" x2="{X(t):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(t), Y0 + 20, str(t), 12, G, 'middle'))
    o.append(txt(X(12), Y0 + 20, 'min', 12, G, 'end'))
    write('fig-3.svg', 720, 390, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
