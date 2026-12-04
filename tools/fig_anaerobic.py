"""Figures for 'Testing anaerobic performance'.
Run from the repo root: python3 tools/fig_anaerobic.py
  -> fig-1.svg  Wingate test of a 75-kg man, synthetic power curve P(t) = 980 (1 - e^(-t/0.9)) (0.38 + 0.62 e^(-t/13)) W;
                peak = best 5-s mean, mean = 30-s mean, fatigue index = (peak - lowest 5-s mean) / peak
  -> fig-2.svg  MART: blood lactate after each 20-s run against speed, before and after a sprint training period (synthetic)
  -> fig-3.svg  MAOD: submaximal VO2-speed line extrapolated to the demand of a supramaximal run (left) and the deficit
                in the run itself (right); VO2max 58, demand 70 ml/kg/min, run 2.5 min, VO2 tau 0.4 min (schematic)"""
import math

DIR = 'posts/testing-anaerobic-performance/'
ACC = '#3f8f7d'
ACCL = '#d2ebe5'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MASS = 75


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
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def frame(o, X0, X1, top, bot):
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')


def wingate(t):
    return 980 * (1 - math.exp(-t / 0.9)) * (0.38 + 0.62 * math.exp(-t / 13))


def mean5(a):
    n = 200
    return sum(wingate(a + 5 * (i + 0.5) / n) for i in range(n)) / n


def fig1():
    o = []
    X0, X1, top, bot = 80, 640, 40, 340
    X = lambda t: X0 + t / 30 * (X1 - X0)
    Y = lambda p: bot - p / 900 * (bot - top)
    starts = [i / 10 for i in range(251)]
    pk_a = max(starts, key=mean5)
    pk, low = mean5(pk_a), mean5(25)
    mean = sum(wingate(30 * (i + 0.5) / 3000) for i in range(3000)) / 3000
    fi = (pk - low) / pk * 100
    ts = [i / 20 for i in range(601)]
    o.append(f'<path d="{path([(X(0), Y(0))] + [(X(t), Y(wingate(t))) for t in ts] + [(X(30), Y(0))])}" fill="{ACCL}" opacity="0.6"/>')
    for a, p, name in ((pk_a, pk, 'peak power'), (25, low, 'lowest 5 s')):
        o.append(f'<rect x="{X(a):.1f}" y="{Y(p):.1f}" width="{X(a + 5) - X(a):.1f}" height="{Y(0) - Y(p):.1f}" '
                 f'fill="{ACC}" opacity="0.25"/>')
        o.append(line(X(a), Y(p), X(a + 5), Y(p), ACC, 2.4))
    o.append(f'<path d="{path([(X(t), Y(wingate(t))) for t in ts])}" fill="none" stroke="{G}" stroke-width="2.4"/>')
    o.append(line(X0, Y(mean), X1, Y(mean), ACC, 1.6, ' stroke-dasharray="6 4"'))
    o.append(txt(X(pk_a + 2.5), Y(pk) - 10, f'peak power {pk:.0f} W ({pk / MASS:.1f} W/kg)', 12, ACC, 'start', 700))
    o.append(txt(X(22), Y(mean) - 8, f'mean power {mean:.0f} W ({mean / MASS:.1f} W/kg)', 12, ACC, 'middle', 700))
    o.append(txt(X(30) - 4, Y(low) - 10, f'lowest 5 s {low:.0f} W', 12, ACC, 'end', 700))
    o.append(txt(X(27.5), Y(low) + 40, f'fatigue index', 12, G, 'middle', 700))
    o.append(txt(X(27.5), Y(low) + 56, f'{fi:.0f} %', 12, G, 'middle', 700))
    frame(o, X0, X1, top, bot)
    for p in range(0, 901, 200):
        o.append(line(X0 - 5, Y(p), X0, Y(p), G, 1.5))
        o.append(txt(X0 - 9, Y(p) + 4, str(p), 12, G, 'end'))
    o.append(txt(X0 - 50, (top + bot) / 2, 'power (W)', 12, G, 'middle', 700, rot=-90))
    for t in range(0, 31, 5):
        o.append(line(X(t), bot, X(t), bot + 5, G, 1.5))
        o.append(txt(X(t), bot + 20, str(t), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'time (s)', 12, G, 'middle', 700))
    write('fig-1.svg', 700, bot + 52, '\n'.join(o) + '\n')
    return pk, mean, low, fi


BEFORE = [(16, 2.3), (17, 2.8), (18, 3.6), (19, 4.8), (20, 6.5), (21, 8.8), (22, 11.6)]
AFTER = [(16, 2.0), (17, 2.4), (18, 3.0), (19, 3.9), (20, 5.2), (21, 7.0), (22, 9.4), (23, 12.3)]


def at_lact(pts, l):
    for (v0, l0), (v1, l1) in zip(pts, pts[1:]):
        if l0 <= l <= l1:
            return v0 + (l - l0) / (l1 - l0) * (v1 - v0)


def fig2():
    o = []
    X0, X1, top, bot = 80, 640, 40, 340
    X = lambda v: X0 + (v - 15.5) / (23.5 - 15.5) * (X1 - X0)
    Y = lambda l: bot - l / 14 * (bot - top)
    o.append(line(X0, Y(5), X1, Y(5), '#aaa', 1.2, ' stroke-dasharray="3 3"'))
    o.append(txt(X0 + 8, Y(5) - 8, '5 mmol/l', 11, '#888', 'start', 700))
    res = {}
    for pts, col, name, sq in ((BEFORE, '#999', 'before', True), (AFTER, ACC, 'after', False)):
        o.append(f'<path d="{path([(X(v), Y(l)) for v, l in pts])}" fill="none" stroke="{col}" stroke-width="2.2"/>')
        for v, l in pts:
            if sq:
                o.append(f'<rect x="{X(v) - 4:.1f}" y="{Y(l) - 4:.1f}" width="8" height="8" fill="{col}"/>')
            else:
                o.append(f'<circle cx="{X(v):.1f}" cy="{Y(l):.1f}" r="5" fill="{col}"/>')
        v5 = at_lact(pts, 5)
        o.append(line(X(v5), Y(5), X(v5), bot, col, 1.4, ' stroke-dasharray="4 3"'))
        o.append(txt(X(pts[-1][0]) + 10, Y(pts[-1][1]) + (4 if sq is False else 22), f'{name}: max {pts[-1][0]} km/h', 12, col, 'start', 700))
        res[name] = v5
    o.append(txt(X(res['before']) - 6, bot - 10, 'speed at 5 mmol/l', 11, G, 'end', 700))
    frame(o, X0, X1, top, bot)
    for l in range(0, 15, 2):
        o.append(line(X0 - 5, Y(l), X0, Y(l), G, 1.5))
        o.append(txt(X0 - 9, Y(l) + 4, str(l), 12, G, 'end'))
    o.append(txt(X0 - 40, (top + bot) / 2, 'blood lactate (mmol/l)', 12, G, 'middle', 700, rot=-90))
    for v in range(16, 24):
        o.append(line(X(v), bot, X(v), bot + 5, G, 1.5))
        o.append(txt(X(v), bot + 20, str(v), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'speed of the 20-s run (km/h)', 12, G, 'middle', 700))
    write('fig-2.svg', 820, bot + 52, '\n'.join(o) + '\n')
    return res


VMAX, DEM, TRUN, TAU, VREST = 58.0, 70.0, 2.5, 0.4, 8.0
SUB = [(10, 37.0), (11, 40.5), (12, 44.2), (13, 47.6), (14, 51.2)]   # ~3.5 ml/kg/min per km/h


def fig3():
    o = []
    # left: VO2 against speed
    X0, X1, top, bot = 70, 330, 50, 330
    X = lambda v: X0 + (v - 9) / (20.5 - 9) * (X1 - X0)
    Y = lambda q: bot - q / 80 * (bot - top)
    k = (SUB[-1][1] - SUB[0][1]) / (SUB[-1][0] - SUB[0][0])
    f = lambda v: SUB[0][1] + k * (v - SUB[0][0])
    vsup = SUB[0][0] + (DEM - SUB[0][1]) / k
    o.append(line(X(9.5), Y(f(9.5)), X(14), Y(f(14)), G, 2.2))
    o.append(line(X(14), Y(f(14)), X(vsup + 0.4), Y(f(vsup + 0.4)), G, 2.0, ' stroke-dasharray="6 4"'))
    o.append(line(X(9), Y(VMAX), X1, Y(VMAX), '#aaa', 1.2, ' stroke-dasharray="3 3"'))
    o.append(txt(X(9.2), Y(VMAX) - 6, 'VO₂max', 11, '#888', 'start', 700))
    for v, q in SUB:
        o.append(f'<circle cx="{X(v):.1f}" cy="{Y(q):.1f}" r="5" fill="{ACC}"/>')
    o.append(line(X(vsup), Y(DEM), X(vsup), bot, ACC, 1.4, ' stroke-dasharray="4 3"'))
    o.append(line(X(9), Y(DEM), X(vsup), Y(DEM), ACC, 1.4, ' stroke-dasharray="4 3"'))
    o.append(f'<circle cx="{X(vsup):.1f}" cy="{Y(DEM):.1f}" r="6" fill="#fff" stroke="{ACC}" stroke-width="2.4"/>')
    o.append(txt(X(vsup) - 8, Y(DEM) - 12, 'demand', 12, ACC, 'end', 700))
    o.append(txt(X(13.3), Y(f(12)) + 36, 'submaximal', 12, ACC, 'middle', 700))
    o.append(txt(X(13.3), Y(f(12)) + 51, 'stages', 12, ACC, 'middle', 700))
    frame(o, X0, X1, top, bot)
    for q in range(0, 81, 20):
        o.append(line(X0 - 5, Y(q), X0, Y(q), G, 1.5))
        o.append(txt(X0 - 9, Y(q) + 4, str(q), 12, G, 'end'))
    o.append(txt(X0 - 42, (top + bot) / 2, 'oxygen uptake (ml/kg/min)', 12, G, 'middle', 700, rot=-90))
    for v in range(10, 21, 2):
        o.append(line(X(v), bot, X(v), bot + 5, G, 1.5))
        o.append(txt(X(v), bot + 20, str(v), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'speed (km/h)', 12, G, 'middle', 700))
    o.append(txt((X0 + X1) / 2, top - 20, '1. find the demand', 13, G, 'middle', 700))
    # right: the supramaximal run
    U0, U1 = 410, 690
    U = lambda t: U0 + (t + 0.5) / (TRUN + 0.5) * (U1 - U0)
    vo2 = lambda t: VREST if t < 0 else VREST + (VMAX - VREST) * (1 - math.exp(-t / TAU))
    ts = [i * TRUN / 200 for i in range(201)]
    o.append(f'<path d="{path([(U(t), Y(DEM)) for t in ts] + [(U(t), Y(vo2(t))) for t in reversed(ts)])}" fill="{ACCL}"/>')
    o.append(line(U(0), Y(DEM), U(TRUN), Y(DEM), ACC, 2.2, ' stroke-dasharray="6 4"'))
    o.append(f'<path d="{path([(U(-0.5), Y(VREST)), (U(0), Y(VREST))] + [(U(t), Y(vo2(t))) for t in ts])}" fill="none" stroke="{G}" stroke-width="2.4"/>')
    up = VREST * TRUN + (VMAX - VREST) * (TRUN - TAU * (1 - math.exp(-TRUN / TAU)))
    maod = DEM * TRUN - up
    o.append(txt(U(0.85), Y(DEM) + 24, 'oxygen deficit', 13, ACC, 'middle', 700))
    o.append(txt(U(0.85), Y(DEM) + 40, f'≈ {maod:.0f} ml/kg', 12, ACC, 'middle', 700))
    o.append(txt(U(TRUN) - 4, Y(DEM) - 8, 'demand', 12, ACC, 'end', 700))
    o.append(txt(U(1.4), Y(vo2(1.4)) + 22, 'measured', 12, G, 'middle', 700))
    frame(o, U0, U1, top, bot)
    for q in range(0, 81, 20):
        o.append(line(U0 - 5, Y(q), U0, Y(q), G, 1.5))
    for t in (0, 1, 2):
        o.append(line(U(t), bot, U(t), bot + 5, G, 1.5))
        o.append(txt(U(t), bot + 20, str(t), 12, G, 'middle'))
    o.append(txt((U0 + U1) / 2, bot + 40, 'time (min)', 12, G, 'middle', 700))
    o.append(txt((U0 + U1) / 2, top - 20, '2. run to exhaustion', 13, G, 'middle', 700))
    write('fig-3.svg', 720, bot + 52, '\n'.join(o) + '\n')
    return vsup, maod


if __name__ == '__main__':
    pk, mean, low, fi = fig1()
    print(f'Wingate peak {pk:.0f} W {pk / MASS:.1f} W/kg, mean {mean:.0f} W {mean / MASS:.1f} W/kg, low {low:.0f}, FI {fi:.0f} %')
    print('MART speed at 5 mmol/l', fig2())
    print('MAOD supramax speed %.1f km/h, deficit %.0f ml/kg' % fig3())
