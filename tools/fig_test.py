"""Figures for 'Measuring maximal oxygen uptake and training zones'.
Run from the repo root: python3 tools/fig_test.py
Synthetic incremental treadmill test of a trained runner (1 % incline, 8 km/h + 1 km/h every 3 min,
exhaustion 1.5 min into the 17 km/h stage; steady-state VO2 = 0.2 ml/kg/m * speed + 3.5, capped at 56 ml/kg/min).
  -> fig-1.svg  protocol: speed steps with lactate samples, breath-by-breath VO2 and 30-s average, plateau
  -> fig-2.svg  blood lactate and heart rate per stage, LT1 (lowest + 0.5 mmol/l) and LT2 (modified Dmax)
  -> fig-3.svg  ventilatory equivalents VE/VO2 and VE/VCO2 (30-s averages), VT1 and VT2
  -> fig-4.svg  three training zones from the thresholds, in speed and heart rate"""
import math
import random

DIR = 'posts/measuring-maximal-oxygen-uptake-and-training-zones/'
ACC = '#3f8f7d'
ACCL = '#d2ebe5'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.5" markerHeight="3.5" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')

SPEEDS = list(range(8, 18))           # km/h, 3-min stages
STAGE = 3.0
T_END = 27 + 1.5                      # min
VO2MAX = 56.0
LACT = [1.3, 1.15, 1.1, 1.25, 1.6, 2.2, 3.1, 4.6, 6.7, 9.3]   # end of each stage (last = at exhaustion)
HR = [126, 134, 142, 150, 157, 164, 171, 178, 185, 190]
VT1_T, VT2_T = 13.4, 19.6             # min (during 12 and 14 km/h stages)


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


def speed_at(t):
    return SPEEDS[min(int(t // STAGE), len(SPEEDS) - 1)]


def vo2_ss(v):
    return min(0.2 * v * 1000 / 60 + 3.5 + 1.0, VO2MAX + 0.5)   # +1: 1 % incline


def vo2_trace(dt=0.05):
    """30-s-like smooth VO2 response: first-order kinetics (tau 0.5 min), capped at VO2max."""
    t, v, out = 0.0, 0.0, []
    v = vo2_ss(SPEEDS[0]) - 3        # comes from warm-up at a lower speed
    while t <= T_END + 1e-9:
        target = vo2_ss(speed_at(t))
        v += (target - v) * dt / 0.5
        v = min(v, VO2MAX)
        out.append((t, v))
        t += dt
    return out


def interp(tr, t):
    for (t0, v0), (t1, v1) in zip(tr, tr[1:]):
        if t0 <= t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
    return tr[-1][1]


def drop(x, y, s=1.0):
    return (f'<path d="M{x:.1f},{y - 9 * s:.1f} C{x + 6 * s:.1f},{y - 1 * s:.1f} {x + 6 * s:.1f},{y + 5 * s:.1f} {x:.1f},{y + 5 * s:.1f} '
            f'C{x - 6 * s:.1f},{y + 5 * s:.1f} {x - 6 * s:.1f},{y - 1 * s:.1f} {x:.1f},{y - 9 * s:.1f} Z" fill="{ACC}"/>')


def time_axis(o, X, bot, label=True):
    for m in range(0, 29, 3):
        o.append(line(X(m), bot, X(m), bot + 5, G, 1.5))
        o.append(txt(X(m), bot + 20, str(m), 12, G, 'middle'))
    if label:
        o.append(txt((X(0) + X(T_END)) / 2, bot + 40, 'time (min)', 12, G, 'middle', 700))


def fig1():
    o = []
    X0, X1 = 90, 690
    X = lambda t: X0 + t / T_END * (X1 - X0)
    # speed strip
    st, sb = 30, 120
    S = lambda v: sb - (v - 7) / (18 - 7) * (sb - st)
    pts = []
    for i, v in enumerate(SPEEDS):
        a, b = i * STAGE, min((i + 1) * STAGE, T_END)
        pts += [(X(a), S(v)), (X(b), S(v))]
    o.append(f'<path d="{path(pts + [(X(T_END), sb), (X(0), sb)])}" fill="{ACCL}" stroke="none"/>')
    o.append(f'<path d="{path(pts)}" fill="none" stroke="{G}" stroke-width="2"/>')
    for i, v in enumerate(SPEEDS):
        a, b = i * STAGE, min((i + 1) * STAGE, T_END)
        o.append(txt((X(a) + X(b)) / 2, S(v) + 16, str(v), 11, G, 'middle', 600))
        o.append(drop(X(b) - 4, S(v) - 12, 0.9))
    o.append(line(X0, sb, X1, sb, G, 1.6))
    o.append(txt(X0 - 12, (st + sb) / 2, 'speed', 12, G, 'end', 700))
    o.append(txt(X0 - 12, (st + sb) / 2 + 15, '(km/h)', 11, G, 'end'))
    o.append(drop(X1 + 24, sb - 22))
    o.append(txt(X1 + 34, sb - 18, 'lactate', 11, ACC, 'start', 700))
    o.append(txt(X1 + 34, sb - 4, 'sample', 11, ACC, 'start', 700))
    # VO2 panel
    top, bot = 150, 390
    lo, hi = 20, 65
    Y = lambda v: bot - (v - lo) / (hi - lo) * (bot - top)
    tr = vo2_trace()
    rnd = random.Random(5)
    t = 0.0
    dots, breaths = [], []
    while t < T_END:
        v = interp(tr, t) + rnd.gauss(0, 2.2)
        breaths.append((t, v))
        dots.append(f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="1.8" fill="#bbb"/>')
        t += (2.6 - 1.4 * (t / T_END)) / 60
    o += dots
    avg = []
    for i, (t, _) in enumerate(breaths):
        win = [v for tt, v in breaths if t - 0.5 < tt <= t]
        if t >= 0.5:
            avg.append((t, sum(win) / len(win)))
    o.append(f'<path d="{path([(X(t), Y(v)) for t, v in avg])}" fill="none" stroke="{ACC}" stroke-width="2.4"/>')
    vmax = max(v for _, v in avg)
    o.append(line(X(21), Y(vmax), X1, Y(vmax), ACC, 1.4, ' stroke-dasharray="5 4"'))
    o.append(txt(X(21) - 6, Y(vmax) + 4, f'VO₂max {vmax:.0f} ml/kg/min', 12, ACC, 'end', 700))
    o.append(txt(X(25.6), Y(vmax) + 40, 'plateau', 12, G, 'middle', 700))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for v in (20, 30, 40, 50, 60):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(txt(X0 - 45, (top + bot) / 2, 'oxygen uptake (ml/kg/min)', 12, G, 'middle', 700, rot=-90))
    o.append(line(X(1), top + 22, X(2.2), top + 22, '#bbb', 4, ' stroke-dasharray="1 4" stroke-linecap="round"'))
    o.append(txt(X(2.6), top + 26, 'single breaths', 12, G))
    o.append(line(X(1), top + 44, X(2.2), top + 44, ACC, 2.4))
    o.append(txt(X(2.6), top + 48, '30-s average', 12, G))
    time_axis(o, X, bot)
    write('fig-1.svg', 780, bot + 52, '\n'.join(o) + '\n')
    return vmax


def lact_fit():
    """Fit L = a + b*exp(c*v) by grid search on c, least squares for a, b."""
    best = None
    for k in range(1, 400):
        c = k / 400
        e = [math.exp(c * v) for v in SPEEDS]
        n = len(e)
        me, ml = sum(e) / n, sum(LACT) / n
        b = sum((x - me) * (y - ml) for x, y in zip(e, LACT)) / sum((x - me) ** 2 for x in e)
        a = ml - b * me
        err = sum((a + b * x - y) ** 2 for x, y in zip(e, LACT))
        if best is None or err < best[0]:
            best = (err, a, b, c)
    _, a, b, c = best
    return lambda v: a + b * math.exp(c * v)


def thresholds():
    f = lact_fit()
    base = min(LACT)
    vs = [8 + i / 100 for i in range(901)]
    lt1 = next(v for v in vs if v > 10 and f(v) >= base + 0.5)
    # modified Dmax: from LT1 on the curve to the last point, furthest point of the curve
    x1, y1, x2, y2 = lt1, f(lt1), SPEEDS[-1], f(SPEEDS[-1])
    d = lambda v: abs((y2 - y1) * v - (x2 - x1) * f(v) + x2 * y1 - y2 * x1)
    lt2 = max((v for v in vs if lt1 < v < x2), key=d)
    return f, lt1, lt2


def hr_at(v):
    return HR[0] + (HR[-1] - HR[0]) * 0 + interp(list(zip(SPEEDS, HR)), v) - HR[0]


def fig2():
    f, lt1, lt2 = thresholds()
    o = []
    X0, X1 = 80, 640
    top, bot = 30, 330
    X = lambda v: X0 + (v - 7.5) / (17.5 - 7.5) * (X1 - X0)
    Y = lambda l: bot - l / 10 * (bot - top)
    H = lambda h: bot - (h - 110) / (200 - 110) * (bot - top)
    # heart rate
    o.append(f'<path d="{path([(X(v), H(h)) for v, h in zip(SPEEDS, HR)])}" fill="none" stroke="#999" stroke-width="1.8"/>')
    for v, h in zip(SPEEDS, HR):
        o.append(f'<rect x="{X(v) - 3.5:.1f}" y="{H(h) - 3.5:.1f}" width="7" height="7" fill="#999"/>')
    # thresholds
    for v, name in ((lt1, 'LT1'), (lt2, 'LT2')):
        o.append(line(X(v), top, X(v), bot, ACC, 1.6, ' stroke-dasharray="5 4"'))
        o.append(txt(X(v), top - 8, f'{name} {v:.1f} km/h', 12, ACC, 'middle', 700))
    # LT1 criterion and Dmax line
    base = min(LACT)
    o.append(line(X(8), Y(base + 0.5), X(lt1), Y(base + 0.5), '#aaa', 1.2, ' stroke-dasharray="3 3"'))
    o.append(txt(X(9.1), Y(base + 0.5) - 8, 'lowest value + 0.5 mmol/l', 11, '#888'))
    o.append(line(X(lt1), Y(f(lt1)), X(17), Y(f(17)), '#aaa', 1.2, ' stroke-dasharray="3 3"'))
    # lactate
    vs = [7.8 + i / 50 for i in range(461)]
    o.append(f'<path d="{path([(X(v), Y(f(v))) for v in vs if f(v) < 10.2])}" fill="none" stroke="{ACC}" stroke-width="2.4"/>')
    for v, l in zip(SPEEDS, LACT):
        o.append(f'<circle cx="{X(v):.1f}" cy="{Y(l):.1f}" r="5" fill="{ACC}"/>')
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for l in range(0, 11, 2):
        o.append(line(X0 - 5, Y(l), X0, Y(l), G, 1.5))
        o.append(txt(X0 - 9, Y(l) + 4, str(l), 12, ACC, 'end'))
    o.append(txt(X0 - 40, (top + bot) / 2, 'blood lactate (mmol/l)', 12, ACC, 'middle', 700, rot=-90))
    for h in range(120, 201, 20):
        o.append(line(X1, H(h), X1 + 5, H(h), G, 1.5))
        o.append(txt(X1 + 9, H(h) + 4, str(h), 12, '#888'))
    o.append(txt(X1 + 48, (top + bot) / 2, 'heart rate (bpm)', 12, '#888', 'middle', 700, rot=90))
    for v in SPEEDS:
        o.append(line(X(v), bot, X(v), bot + 5, G, 1.5))
        o.append(txt(X(v), bot + 20, str(v), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'speed (km/h)', 12, G, 'middle', 700))
    write('fig-2.svg', 720, bot + 52, '\n'.join(o) + '\n')
    return lt1, lt2


EO2 = [(0, 25.5), (VT1_T, 24.3), (VT2_T, 28.2), (T_END, 38.0)]     # RER = (VE/VO2) / (VE/VCO2):
ECO2 = [(0, 31.0), (VT1_T, 28.2), (VT2_T, 28.0), (T_END, 33.5)]    # ~0.82 -> 0.86 -> 1.0 -> 1.13


def vent_eq(t):
    """Piecewise-linear VE/VO2 and VE/VCO2 against time, smoothed over +-1 min (schematic)."""
    sm = lambda k: sum(interp(k, min(max(t + d / 10, 0), T_END)) for d in range(-10, 11)) / 21
    return sm(EO2), sm(ECO2)


def fig3():
    o = []
    X0, X1 = 80, 660
    top, bot = 50, 330
    X = lambda t: X0 + t / T_END * (X1 - X0)
    lo, hi = 20, 40
    Y = lambda v: bot - (v - lo) / (hi - lo) * (bot - top)
    rnd = random.Random(11)
    pts1, pts2 = [], []
    t = 0.5
    while t <= T_END:
        a, b = vent_eq(t)
        pts1.append((t, a + rnd.gauss(0, 0.35)))
        pts2.append((t, b + rnd.gauss(0, 0.35)))
        t += 0.5
    for t, name in ((VT1_T, 'VT1'), (VT2_T, 'VT2')):
        o.append(line(X(t), top, X(t), bot, ACC, 1.6, ' stroke-dasharray="5 4"'))
        o.append(txt(X(t), top - 8, f'{name} {speed_at(t)} km/h', 12, ACC, 'middle', 700))
    o.append(f'<path d="{path([(X(t), Y(v)) for t, v in pts2])}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for t, v in pts2:
        o.append(f'<rect x="{X(t) - 3.5:.1f}" y="{Y(v) - 3.5:.1f}" width="7" height="7" fill="{G}"/>')
    o.append(f'<path d="{path([(X(t), Y(v)) for t, v in pts1])}" fill="none" stroke="{ACC}" stroke-width="1.6"/>')
    for t, v in pts1:
        o.append(f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="4" fill="{ACC}"/>')
    o.append(txt(X(4), Y(vent_eq(4)[1]) - 14, 'VE/VCO₂', 13, G, 'middle', 700))
    o.append(txt(X(4), Y(vent_eq(4)[0]) + 22, 'VE/VO₂', 13, ACC, 'middle', 700))
    o.append(txt(X((VT1_T + VT2_T) / 2), top + 24, 'VE/VO₂ rises,', 12, G, 'middle'))
    o.append(txt(X((VT1_T + VT2_T) / 2), top + 40, 'VE/VCO₂ stays flat', 12, G, 'middle'))
    o.append(txt(X(VT2_T + 4.4), top + 24, 'both rise', 12, G, 'middle'))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for v in range(20, 41, 5):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(txt(X0 - 42, (top + bot) / 2, 'ventilatory equivalent', 12, G, 'middle', 700, rot=-90))
    time_axis(o, X, bot)
    write('fig-3.svg', 720, bot + 52, '\n'.join(o) + '\n')


def fig4(lt1, lt2, vmax):
    o = []
    X0, X1 = 60, 680
    vmin, vtop = 8, 17
    vvo2 = 16.0
    X = lambda v: X0 + (v - vmin) / (vtop - vmin) * (X1 - X0)
    y, h = 70, 56
    zones = [(vmin, lt1, 'Zone 1', 'easy', '#e9f5f2'), (lt1, lt2, 'Zone 2', 'moderate', ACCL),
             (lt2, vtop, 'Zone 3', 'hard', '#9fd0c4')]
    for a, b, name, desc, col in zones:
        o.append(f'<rect x="{X(a):.1f}" y="{y}" width="{X(b) - X(a):.1f}" height="{h}" fill="{col}"/>')
        o.append(txt((X(a) + X(b)) / 2, y + 25, name, 14, G, 'middle', 700))
        o.append(txt((X(a) + X(b)) / 2, y + 43, desc, 12, G, 'middle'))
    o.append(f'<rect x="{X0}" y="{y}" width="{X1 - X0}" height="{h}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    hr = lambda v: interp(list(zip(SPEEDS, HR)), v)
    for v, name in ((lt1, 'LT1'), (lt2, 'LT2'), (vvo2, 'VO₂max')):
        if name == 'VO₂max':
            o.append(line(X(v), y - 22, X(v), y, ACC, 1.8))
            o.append(line(X(v), y + h, X(v), y + h + 10, ACC, 1.8))
        else:
            o.append(line(X(v), y - 22, X(v), y + h + 10, ACC, 1.8))
        o.append(txt(X(v), y - 28, name, 12, ACC, 'middle', 700))
        o.append(txt(X(v), y + h + 28, f'{v:.1f} km/h', 12, G, 'middle', 600))
        o.append(txt(X(v), y + h + 46, f'{hr(v):.0f} bpm', 12, '#888', 'middle', 600))
    o.append(txt(X0 - 8, y + h + 28, 'speed', 12, G, 'end', 700))
    o.append(txt(X0 - 8, y + h + 46, 'HR', 12, '#888', 'end', 700))
    write('fig-4.svg', 720, y + h + 62, '\n'.join(o) + '\n')
    return hr(lt1), hr(lt2)


if __name__ == '__main__':
    vmax = fig1()
    lt1, lt2 = fig2()
    fig3()
    h1, h2 = fig4(lt1, lt2, vmax)
    print(f'VO2max {vmax:.1f}  LT1 {lt1:.2f} km/h {h1:.0f} bpm  LT2 {lt2:.2f} km/h {h2:.0f} bpm')
