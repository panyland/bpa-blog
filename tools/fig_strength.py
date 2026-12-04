"""Figures for 'Testing strength and power'.
Run from the repo root: python3 tools/fig_strength.py
  -> fig-1.svg  schematic force-velocity curve (Hill, a = 0.25; eccentric plateau 1.5 F0) with where isometric,
                isokinetic and isoinertial tests sample it
  -> fig-2.svg  loaded squat jump force-velocity profile of a 75-kg athlete (F0 34 N/kg, v0 3.2 m/s, loads 0-80 kg)
                and a second athlete with the same Pmax (F0 27.2 N/kg, v0 4.0 m/s); power curves P = F v
  -> fig-3.svg  schematic training effects: baseline (F0 30, v0 3.4), after heavy strength training (F0 34, v0 3.3),
                after light ballistic training (F0 30.5, v0 3.9)"""
import math

DIR = 'posts/testing-strength-and-power/'
ACC = '#3f8f7d'
ACCL = '#d2ebe5'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>'
        f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def hill(v):
    """Normalised force at normalised velocity (shortening positive)."""
    if v >= 0:
        return (1 - v) / (1 + v / 0.25)
    return 1.5 - 0.5 * math.exp(8 * v)


def fig1():
    o = []
    X0, X1, top, bot = 70, 690, 40, 330
    xz = X0 + (X1 - X0) * 0.3
    X = lambda v: xz + v * (X1 - xz)
    Y = lambda f: bot - f / 1.65 * (bot - top)
    # isoinertial band
    a, b = 0.06, 0.42
    vs = [a + (b - a) * i / 60 for i in range(61)]
    band = [(X(v), Y(hill(v) + 0.07)) for v in vs] + [(X(v), Y(max(hill(v) - 0.07, 0))) for v in reversed(vs)]
    o.append(f'<path d="{path(band)}" fill="{ACCL}"/>')
    vs = [-0.43 + i / 200 for i in range(287)]
    o.append(f'<path d="{path([(X(v), Y(hill(v))) for v in vs if v <= 1])}" fill="none" stroke="{G}" stroke-width="2.4"/>')
    o.append(line(xz, top, xz, bot, '#999', 1.2))
    # isokinetic points
    for v in (-0.3, -0.15, 0.1, 0.25, 0.45, 0.65):
        o.append(f'<rect x="{X(v) - 5:.1f}" y="{Y(hill(v)) - 5:.1f}" width="10" height="10" fill="#fff" stroke="{G}" stroke-width="2"/>')
    # isometric point
    o.append(f'<circle cx="{xz:.1f}" cy="{Y(1):.1f}" r="8" fill="{ACC}"/>')
    o.append(txt(xz + 12, Y(1) - 10, 'isometric', 13, ACC, 'start', 700))
    o.append(txt(xz + 12, Y(1) + 6, 'v = 0', 11, ACC, 'start'))
    o.append(txt(X(-0.22), Y(1.5) - 14, 'isokinetic: set speeds', 12, G, 'middle', 700))
    o.append(txt(X(0.48), Y(hill(0.35)) - 8, 'isoinertial', 13, ACC, 'start', 700))
    o.append(txt(X(0.48), Y(hill(0.35)) + 8, 'free weights, jumps, throws', 11, ACC, 'start'))
    o.append(txt(X(a) - 4, Y(hill(a)) + 4, '1RM', 11, ACC, 'end', 700))
    o.append(txt(X(b) + 4, Y(hill(b)) + 26, 'unloaded jump', 11, ACC, 'middle', 700))
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(line(X0, top, X0, bot, G, 1.6))
    o.append(txt(X0 - 12, (top + bot) / 2, 'force', 12, G, 'middle', 700, rot=-90))
    o.append(txt((X0 + xz) / 2, bot + 22, '← eccentric (lengthening)', 12, G, 'middle', 700))
    o.append(txt((xz + X1) / 2, bot + 22, 'concentric (shortening) →', 12, G, 'middle', 700))
    o.append(txt(xz, bot + 22, '0', 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 44, 'velocity', 12, G, 'middle', 700))
    write('fig-1.svg', 720, bot + 56, '\n'.join(o) + '\n')


A = (34.0, 3.2)
B = (27.2, 4.0)
LOADS = [0, 20, 40, 60, 80]
MASS = 75


def fig2():
    o = []
    X0, X1, top, bot = 80, 620, 40, 340
    X = lambda v: X0 + v / 4.2 * (X1 - X0)
    Y = lambda f: bot - f / 40 * (bot - top)       # N/kg and W/kg share the scale
    pmax = A[0] * A[1] / 4
    for (F0, v0), col, dash, name in ((B, '#999', ' stroke-dasharray="7 5"', 'B'), (A, ACC, '', 'A')):
        o.append(line(X(0), Y(F0), X(v0), Y(0), col, 2.4, dash))
        vs = [v0 * i / 100 for i in range(101)]
        o.append(f'<path d="{path([(X(v), Y(F0 * (1 - v / v0) * v)) for v in vs])}" fill="none" stroke="{col}" stroke-width="1.8"{dash}/>')
        o.append(f'<circle cx="{X(v0 / 2):.1f}" cy="{Y(pmax):.1f}" r="5" fill="{col}"/>')
    # data points of A: mean push-off velocity for each load (unloaded 1.45 m/s, slower with load)
    pts = []
    for kg in LOADS:
        v = 1.45 * (MASS / (MASS + kg)) ** 0.85
        pts.append((v, A[0] * (1 - v / A[1])))
    for v, f in pts:
        o.append(f'<circle cx="{X(v):.1f}" cy="{Y(f):.1f}" r="6" fill="#fff" stroke="{ACC}" stroke-width="2.4"/>')
    o.append(txt(X(pts[-1][0]) + 8, Y(pts[-1][1]) - 12, '+80 kg', 11, ACC, 'start', 700))
    o.append(txt(X(pts[0][0]) + 10, Y(pts[0][1]) - 10, 'unloaded', 11, ACC, 'start', 700))
    o.append(txt(X(0) + 8, Y(A[0]) - 4, 'F₀', 13, ACC, 'start', 700))
    o.append(txt(X(A[1]) + 6, Y(0) - 6, 'v₀', 13, ACC, 'start', 700))
    o.append(txt(X(1.8), Y(pmax) - 14, f'Pmax {pmax:.0f} W/kg for both', 12, G, 'middle', 700))
    o.append(txt(X(0.5), Y(8), 'power', 12, G, 'start', 700))
    o.append(txt(X(2.75), Y(36), 'A: force-oriented', 12, ACC, 'start', 700))
    o.append(txt(X(2.75), Y(36) + 15, f'F₀ {A[0]:.0f} N/kg, v₀ {A[1]:.1f} m/s', 11, ACC, 'start'))
    o.append(txt(X(2.75), Y(36) + 36, 'B: velocity-oriented', 12, '#888', 'start', 700))
    o.append(txt(X(2.75), Y(36) + 51, f'F₀ {B[0]:.0f} N/kg, v₀ {B[1]:.1f} m/s', 11, '#888', 'start'))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for f in range(0, 41, 10):
        o.append(line(X0 - 5, Y(f), X0, Y(f), G, 1.5))
        o.append(txt(X0 - 9, Y(f) + 4, str(f), 12, G, 'end'))
    o.append(txt(X0 - 44, (top + bot) / 2, 'force (N/kg) · power (W/kg)', 12, G, 'middle', 700, rot=-90))
    for v in range(0, 5):
        o.append(line(X(v), bot, X(v), bot + 5, G, 1.5))
        o.append(txt(X(v), bot + 20, str(v), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'velocity (m/s)', 12, G, 'middle', 700))
    write('fig-2.svg', 720, bot + 52, '\n'.join(o) + '\n')
    return pts


BASE = (30.0, 3.4)
HEAVY = (34.0, 3.3)
BALL = (30.5, 3.9)


def fig3():
    o = []
    X0, X1, top, bot = 80, 640, 40, 340
    X = lambda v: X0 + v / 4.2 * (X1 - X0)
    Y = lambda f: bot - f / 40 * (bot - top)
    F = lambda p, v: p[0] * (1 - v / p[1])
    # training zones along the baseline
    for v1, v2, lab, sub in ((0.15, 0.75, 'heavy loads', 'slow, > 80 % 1RM'), (1.9, 2.8, 'light loads, jumps', 'fast, ballistic')):
        o.append(f'<path d="{path([(X(v1), Y(F(BASE, v1) + 2.2)), (X(v2), Y(F(BASE, v2) + 2.2)), (X(v2), Y(F(BASE, v2) - 2.2)), (X(v1), Y(F(BASE, v1) - 2.2))])}" fill="{ACCL}"/>')
        lx, ly = (X(v1), Y(F(BASE, v2) - 2.2) + 18) if v1 < 1 else (X(v2) + 8, Y(12.5))
        o.append(txt(lx, ly, lab, 12, G, 'start', 700))
        o.append(txt(lx, ly + 15, sub, 11, G, 'start'))
    o.append(line(X(0), Y(HEAVY[0]), X(HEAVY[1]), Y(0), ACC, 2.2, ' stroke-dasharray="7 5"'))
    o.append(line(X(0), Y(BALL[0]), X(BALL[1]), Y(0), ACC, 2.2, ' stroke-dasharray="2 4"'))
    o.append(line(X(0), Y(BASE[0]), X(BASE[1]), Y(0), G, 2.6))
    o.append(line(X(0) + 14, Y(BASE[0]) - 4, X(0) + 14, Y(HEAVY[0]) + 6, ACC, 2, ' marker-end="url(#aa)"'))
    o.append(line(X(BASE[1]) + 4, Y(0) - 14, X(BALL[1]) - 8, Y(0) - 14, ACC, 2, ' marker-end="url(#aa)"'))
    o.append(txt(X(0) + 22, Y(HEAVY[0]) - 2, 'F₀ up', 12, ACC, 'start', 700))
    o.append(txt(X(BALL[1]) - 4, Y(0) - 22, 'v₀ up', 12, ACC, 'end', 700))
    lx, ly = X(2.55), Y(37)
    for i, (lab, col, dash, w) in enumerate((('before', G, '', 2.6),
                                            ('after heavy strength training', ACC, ' stroke-dasharray="7 5"', 2.2),
                                            ('after ballistic training', ACC, ' stroke-dasharray="2 4"', 2.2))):
        o.append(line(lx, ly + 18 * i, lx + 30, ly + 18 * i, col, w, dash))
        o.append(txt(lx + 38, ly + 18 * i + 4, lab, 12, col, 'start', 700))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for f in range(0, 41, 10):
        o.append(line(X0 - 5, Y(f), X0, Y(f), G, 1.5))
        o.append(txt(X0 - 9, Y(f) + 4, str(f), 12, G, 'end'))
    o.append(txt(X0 - 40, (top + bot) / 2, 'force (N/kg)', 12, G, 'middle', 700, rot=-90))
    for v in range(0, 5):
        o.append(line(X(v), bot, X(v), bot + 5, G, 1.5))
        o.append(txt(X(v), bot + 20, str(v), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'velocity (m/s)', 12, G, 'middle', 700))
    write('fig-3.svg', 700, bot + 52, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    pts = fig2()
    print('A points (v m/s, F N/kg):', ', '.join(f'{v:.2f}/{f:.1f}' for v, f in pts))
    fig3()
