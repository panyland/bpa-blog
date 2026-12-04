"""Figures for 'Training principles and supercompensation'.
Run from the repo root: python3 tools/fig_train.py
  -> fig-1.svg  Schematic supercompensation curve: capacity falls during the session (t = 0 ... 0.3 d), then
                recovers as p(s) = e^(-s/2.5) - 2 e^(-s/0.8) (s = days after the session): back to baseline
                at ~0.8 d, peak ~+0.29 at ~2.2 d, slow return to baseline
  -> neural fig-1.svg  Interpolated twitch technique: knee-extension MVC (700 N) with a supramaximal stimulus on the
                plateau (superimposed twitch 24 N) and at rest after the MVC (potentiated resting twitch 200 N);
                twitch shape A (t/tp) e^(1 - t/tp), tp = 0.09 s (schematic)
  -> hypertrophy fig-1.svg  Fibre cross-section before and after training: more and thicker myofibrils (one splitting),
                more nuclei, a satellite cell fusing and donating a new nucleus (schematic)
  -> endurance fig-1.svg  Training intensity distributions (share of training time in zones 1-3) as stacked bars:
                polarised 80/5/15, pyramidal 78/17/5, threshold 50/40/10 (typical examples)
  -> managing-training-load fig-1.svg  Fitness-fatigue model (k1 = 1, k2 = 3, tau1 = 42 d, tau2 = 10 d): two 4-week
                blocks (load 1.0, 1.15, 1.3, 0.6; +10 % per block), three hard weeks and a 2-week taper (55 % and 40 %
                of the last hard week), after 100 days of steady load 0.8 (schematic)"""
import math

DIR = 'posts/training-principles-and-supercompensation/'
DIR2 = 'posts/neural-and-muscular-adaptations-to-strength-training/'
DIR3 = 'posts/muscle-hypertrophy/'
DIR4 = 'posts/endurance-training-adaptations/'
DIR5 = 'posts/managing-training-load/'
ACC = '#6e9a4f'
ACCL = '#e1eed6'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
SES = 0.3


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def write(name, w, h, body, d=None):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    d = d or DIR
    open(d + name, 'w').write(svg)
    print(d + name)


def cap(t):
    if t <= 0:
        return 0.0
    if t <= SES:
        return -t / SES
    s = t - SES
    return math.exp(-s / 2.5) - 2 * math.exp(-s / 0.8)


def fig1():
    o = []
    X0, X1, top, bot = 70, 670, 30, 330
    T0, T1 = -1.2, 9.5
    X = lambda t: X0 + (t - T0) / (T1 - T0) * (X1 - X0)
    Y = lambda p: top + (0.55 - p) / (0.55 + 1.2) * (bot - top)
    ts = [T0 + i * (T1 - T0) / 1000 for i in range(1001)]
    pts = [(t, cap(t)) for t in ts]
    # zero crossing and peak after the session
    s0 = math.log(2) / (1 / 0.8 - 1 / 2.5)
    sp = math.log(2 * 2.5 / 0.8) / (1 / 0.8 - 1 / 2.5)
    tz, tp = SES + s0, SES + sp
    pk = cap(tp)
    # training session band
    o.append(f'<rect x="{X(0):.1f}" y="{top}" width="{X(SES) - X(0):.1f}" height="{bot - top}" fill="#ececec"/>')
    # supercompensation area
    sup = [(X(t), Y(p)) for t, p in pts if t >= tz]
    o.append(f'<path d="{path([(X(tz), Y(0))] + sup + [(X(T1), Y(0))])}" fill="{ACCL}"/>')
    # baseline
    o.append(line(X0, Y(0), X1, Y(0), '#888', 1.4, ' stroke-dasharray="6 4"'))
    o.append(txt(X(T0) + 8, Y(0) - 8, 'starting level', 12, '#666'))
    # curve
    o.append(f'<path d="{path([(X(t), Y(p)) for t, p in pts])}" fill="none" stroke="{G}" stroke-width="2.6"/>')
    # labels
    o.append(txt(X(SES / 2), top + 18, 'training', 12, G, 'middle', 700))
    o.append(txt(X(SES / 2), top + 33, 'session', 12, G, 'middle', 700))
    o.append(txt(X(SES) - 10, Y(-0.55), 'fatigue', 13, G, 'end', 700))
    o.append(txt(X(SES + 0.55), Y(-0.85), 'recovery', 13, G, 'start', 700))
    o.append(txt(X(tp), Y(pk) - 14, 'supercompensation', 13, ACC, 'middle', 700))
    o.append(txt(X(6.6), Y(0.22), 'return to the starting level', 13, G, 'middle', 700))
    # next session marker at the peak
    o.append(line(X(tp), Y(pk), X(tp), Y(-0.55), ACC, 1.6, ' stroke-dasharray="4 4"'))
    o.append(f'<circle cx="{X(tp):.1f}" cy="{Y(pk):.1f}" r="4.5" fill="{ACC}"/>')
    o.append(txt(X(tp) + 8, Y(-0.42), 'best time for', 12, ACC, 'start', 700))
    o.append(txt(X(tp) + 8, Y(-0.42) + 15, 'the next session', 12, ACC, 'start', 700))
    # axes
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(line(X0, top, X0, bot, G, 1.6))
    o.append(f'<path d="M{X1},{bot} l-9,-5 v10 z" fill="{G}"/>')
    o.append(f'<path d="M{X0},{top} l-5,9 h10 z" fill="{G}"/>')
    o.append(txt(X1, bot + 22, 'time', 12, G, 'end', 700))
    o.append(txt(X0 - 16, (top + bot) / 2, 'performance capacity', 12, G, 'middle', 700, rot=-90))
    write('fig-1.svg', 700, 360, '\n'.join(o) + '\n')


def twitch(t, a, tp=0.09):
    return a * (t / tp) * math.exp(1 - t / tp) if t > 0 else 0.0


MVC, SUP, REST = 700, 24, 200
T_ON, T_OFF, T_SUP, T_REST = 1.0, 4.6, 3.2, 6.2


def force(t):
    f = 0.0
    if t > T_ON:
        f = MVC * (1 - math.exp(-(t - T_ON) / 0.25))
        f -= 12 * max(0.0, t - T_ON - 1.2)
    if t > T_OFF:
        f *= math.exp(-(t - T_OFF) / 0.15)
    return f + twitch(t - T_SUP, SUP) + twitch(t - T_REST, REST)


def neural_fig1():
    o = []
    X0, X1, top, bot = 80, 670, 40, 330
    T0, T1 = 0, 8
    X = lambda t: X0 + (t - T0) / (T1 - T0) * (X1 - X0)
    Y = lambda f: bot - f / 800 * (bot - top)
    ts = [T0 + i * (T1 - T0) / 4000 for i in range(4001)]
    o.append(f'<path d="{path([(X(t), Y(force(t))) for t in ts])}" fill="none" stroke="{G}" stroke-width="2.2"/>')
    # stimulus markers
    for ts_, lab in ((T_SUP, 'stimulus'), (T_REST, 'stimulus')):
        x = X(ts_)
        o.append(line(x, bot, x, Y(force(ts_)) + 6, ACC, 1.3, ' stroke-dasharray="4 4"'))
        o.append(f'<path d="M{x:.1f},{bot - 2} l-5,-11 h10 z" fill="{ACC}"/>')
        o.append(txt(x, bot + 18, lab, 11, ACC, 'middle', 700))
    # superimposed twitch zoom
    base = force(T_SUP)
    xs, yb, yt = X(T_SUP + 0.09), Y(base), Y(base + SUP)
    o.append(line(xs + 14, yb, xs + 14, yt, ACC, 1.6))
    o.append(line(xs + 9, yb, xs + 19, yb, ACC, 1.6))
    o.append(line(xs + 9, yt, xs + 19, yt, ACC, 1.6))
    o.append(txt(xs + 26, yt - 26, 'superimposed twitch', 12, ACC, 'start', 700))
    o.append(txt(xs + 26, yt - 11, f'{SUP} N', 12, ACC, 'start', 700))
    # resting twitch bracket
    xr = X(T_REST + 0.09)
    o.append(line(xr + 16, Y(0), xr + 16, Y(REST), ACC, 1.6))
    o.append(line(xr + 11, Y(0), xr + 21, Y(0), ACC, 1.6))
    o.append(line(xr + 11, Y(REST), xr + 21, Y(REST), ACC, 1.6))
    o.append(txt(xr + 28, Y(REST) + 4, 'resting twitch', 12, ACC, 'start', 700))
    o.append(txt(xr + 28, Y(REST) + 19, f'{REST} N', 12, ACC, 'start', 700))
    o.append(txt(X(2.25), Y(520), 'maximal voluntary', 12, G, 'middle', 700))
    o.append(txt(X(2.25), Y(520) + 15, 'contraction', 12, G, 'middle', 700))
    va = (1 - SUP / REST) * 100
    o.append(txt(X(6.6), Y(560), 'voluntary activation', 13, G, 'middle', 700))
    o.append(txt(X(6.6), Y(560) + 20, f'(1 − {SUP} / {REST}) · 100 % = {va:.0f} %', 13, G, 'middle'))
    # axes
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(line(X0, top, X0, bot, G, 1.6))
    for f in range(0, 801, 200):
        o.append(line(X0 - 5, Y(f), X0, Y(f), G, 1.5))
        o.append(txt(X0 - 9, Y(f) + 4, str(f), 12, G, 'end'))
    for t in range(0, 9, 2):
        o.append(line(X(t), bot, X(t), bot + 5, G, 1.5))
        o.append(txt(X(t), bot + 34, str(t), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 52, 'time (s)', 12, G, 'middle', 700))
    o.append(txt(X0 - 50, (top + bot) / 2, 'force (N)', 12, G, 'middle', 700, rot=-90))
    write('fig-1.svg', 700, 400, '\n'.join(o) + '\n', DIR2)


def nucleus(o, cx, cy, R, a, col=G, inset=7):
    t = math.radians(a)
    x, y = cx + (R - inset) * math.cos(t), cy + (R - inset) * math.sin(t)
    o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="4.5" transform="rotate({a + 90} {x:.1f} {y:.1f})" fill="{col}"/>')
    return x, y


def satellite(o, cx, cy, R, a, col):
    t = math.radians(a)
    x, y = cx + (R + 5) * math.cos(t), cy + (R + 5) * math.sin(t)
    o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="17" ry="8.5" transform="rotate({a + 90} {x:.1f} {y:.1f})" '
             f'fill="#fff" stroke="{col}" stroke-width="1.8"/>')
    o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="4" transform="rotate({a + 90} {x:.1f} {y:.1f})" fill="{col}"/>')
    return x, y


def fibre(o, cx, cy, R, r, gap, split=None):
    """Fibre outline and hex-packed myofibrils (radius r); split = grid (i, j) of a myofibril drawn as splitting."""
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fafafa" stroke="{G}" stroke-width="2.2"/>')
    d = 2 * r + gap
    n = int(R / d) + 2
    sp = None
    for j in range(-n, n + 1):
        for i in range(-n, n + 1):
            x = cx + (i + 0.5 * (j % 2)) * d
            y = cy + j * d * math.sqrt(3) / 2
            if math.hypot(x - cx, y - cy) > R - r - 16:
                continue
            if (i, j) == split:
                sp = (x, y)
                continue
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{ACCL}" stroke="{ACC}" stroke-width="1.3"/>')
    if sp:
        x, y = sp
        for dx in (-0.62 * r, 0.62 * r):
            o.append(f'<circle cx="{x + dx:.1f}" cy="{y:.1f}" r="{0.8 * r:.1f}" fill="{ACCL}" stroke="{ACC}" stroke-width="1.3"/>')
    return sp


def hyp_fig1():
    o = []
    cy = 210
    x1, R1 = 160, 92
    x2, R2 = 490, 140
    fibre(o, x1, cy, R1, 6.5, 3.5)
    nb = [nucleus(o, x1, cy, R1, a) for a in (200, 320, 80)]
    sx, sy = satellite(o, x1, cy, R1, 35, G)
    sp = fibre(o, x2, cy, R2, 9.5, 3.5, split=(2, -2))
    for a in (200, 250, 320, 20, 140, 100):
        nucleus(o, x2, cy, R2, a)
    nx, ny = nucleus(o, x2, cy, R2, 62, ACC)
    fx, fy = satellite(o, x2, cy, R2, 40, ACC)
    # arrow
    o.append(line(262, cy, 318, cy, G, 2))
    o.append(f'<path d="M330,{cy} l-11,-6 v12 z" fill="{G}"/>')
    o.append(txt(294, cy - 12, 'training', 13, G, 'middle', 700))
    # titles
    o.append(txt(x1, 40, 'before', 14, G, 'middle', 700))
    o.append(txt(x2, 40, 'after training', 14, G, 'middle', 700))
    # labels, before
    o.append(txt(20, 95, 'myofibril', 12, ACC, 'start', 700))
    o.append(line(60, 101, x1 - 22, cy - 40, ACC, 1.2))
    o.append(txt(20, 330, 'nucleus', 12, G, 'start', 700))
    o.append(line(45, 318, nb[0][0] - 6, nb[0][1] + 6, G, 1.2))
    o.append(txt(sx + 6, sy + 34, 'satellite cell', 12, G, 'start', 700))
    # labels, after
    o.append(txt(690, 75, 'myofibril', 12, ACC, 'end', 700))
    o.append(txt(690, 90, 'splitting', 12, ACC, 'end', 700))
    o.append(line(660, 97, sp[0] + 14, sp[1] - 4, ACC, 1.2))
    o.append(txt(fx + 20, fy + 8, 'satellite cell', 12, ACC, 'start', 700))
    o.append(txt(fx + 20, fy + 23, 'fusing', 12, ACC, 'start', 700))
    o.append(txt(nx - 70, ny + 50, 'new nucleus', 12, ACC, 'end', 700))
    o.append(line(nx - 68, ny + 40, nx - 6, ny + 6, ACC, 1.2))
    write('fig-1.svg', 700, 390, '\n'.join(o) + '\n', DIR3)


def end_fig1():
    o = []
    rows = (('polarised', (80, 5, 15)), ('pyramidal', (78, 17, 5)), ('threshold', (50, 40, 10)))
    cols = ('#e1eed6', '#a9c98f', '#6e9a4f')
    tcol = (G, G, '#fff')
    X0, X1 = 140, 670
    X = lambda p: X0 + p / 100 * (X1 - X0)
    top, h, gap = 70, 52, 30
    for k, (name, vals) in enumerate(rows):
        y = top + k * (h + gap)
        o.append(txt(X0 - 14, y + h / 2 + 5, name, 14, G, 'end', 700))
        acc = 0
        for z, v in enumerate(vals):
            o.append(f'<rect x="{X(acc):.1f}" y="{y}" width="{X(acc + v) - X(acc):.1f}" height="{h}" '
                     f'fill="{cols[z]}" stroke="#fff" stroke-width="1.5"/>')
            if v >= 8:
                o.append(txt((X(acc) + X(acc + v)) / 2, y + h / 2 + 5, f'{v} %', 13, tcol[z], 'middle', 700))
            acc += v
        o.append(f'<rect x="{X0}" y="{y}" width="{X1 - X0}" height="{h}" fill="none" stroke="{G}" stroke-width="1.4"/>')
    # legend
    for z, lab in enumerate(('zone 1', 'zone 2', 'zone 3')):
        lx = X0 + z * 130
        o.append(f'<rect x="{lx}" y="24" width="18" height="18" fill="{cols[z]}" stroke="{G}" stroke-width="1"/>')
        o.append(txt(lx + 26, 38, lab, 13, G, 'start', 700))
    yb = top + 3 * (h + gap) - gap + 12
    o.append(line(X0, yb, X1, yb, G, 1.4))
    for p in range(0, 101, 20):
        o.append(line(X(p), yb, X(p), yb + 5, G, 1.4))
        o.append(txt(X(p), yb + 21, str(p), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, yb + 42, 'share of training time (%)', 12, G, 'middle', 700))
    write('fig-1.svg', 700, yb + 55, '\n'.join(o) + '\n', DIR4)


def load_fig1():
    weeks = []
    for b in range(3):
        m = 1 + 0.1 * b
        weeks += [1.0 * m, 1.15 * m, 1.3 * m] + ([0.6 * m] if b < 2 else [])
    last = weeks[-1]
    weeks += [0.55 * last, 0.4 * last]
    easy = (3, 7, 11, 12)
    pre = 100
    daily = [0.8] * pre + [w for w in weeks for _ in range(7)]
    n = len(daily)
    fit, fat = [0.0] * (n + 1), [0.0] * (n + 1)
    for t in range(1, n + 1):
        fit[t] = fit[t - 1] * math.exp(-1 / 42) + daily[t - 1]
        fat[t] = fat[t - 1] * math.exp(-1 / 10) + 3 * daily[t - 1]
    days = list(range(pre, n + 1))
    F = [fit[t] for t in days]
    D = [fat[t] for t in days]
    P = [f - d for f, d in zip(F, D)]
    o = []
    X0, X1 = 80, 670
    T = len(weeks) * 7
    X = lambda d: X0 + d / T * (X1 - X0)
    panels = ((40, 185), (205, 330))
    lt, lb = 350, 410
    for top, bot in panels + ((lt, lb),):
        for k in easy:
            o.append(f'<rect x="{X(7 * k):.1f}" y="{top}" width="{X(7) - X(0):.1f}" height="{bot - top}" fill="#f2f2f2"/>')
    # fitness and fatigue
    top, bot = panels[0]
    lo, hi = min(D) * 0.9, max(F) * 1.05
    Y = lambda v: bot - (v - lo) / (hi - lo) * (bot - top)
    o.append(f'<path d="{path([(X(i), Y(v)) for i, v in enumerate(F)])}" fill="none" stroke="{ACC}" stroke-width="2.4"/>')
    o.append(f'<path d="{path([(X(i), Y(v)) for i, v in enumerate(D)])}" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="6 4"/>')
    o.append(txt(X(10), Y(F[10]) - 10, 'fitness', 13, ACC, 'middle', 700))
    o.append(txt(X(10), Y(D[10]) + 22, 'fatigue', 13, '#777', 'middle', 700))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    # performance
    top, bot = panels[1]
    lo, hi = min(P), max(P)
    pad = (hi - lo) * 0.15
    Y = lambda v: bot - (v - lo + pad) / (hi - lo + 2 * pad) * (bot - top)
    o.append(f'<path d="{path([(X(i), Y(v)) for i, v in enumerate(P)])}" fill="none" stroke="{G}" stroke-width="2.8"/>')
    o.append(line(X0, Y(P[0]), X1, Y(P[0]), '#999', 1.2, ' stroke-dasharray="4 4"'))
    ip = max(range(len(P)), key=lambda i: P[i])
    o.append(f'<circle cx="{X(ip):.1f}" cy="{Y(P[ip]):.1f}" r="5" fill="{G}"/>')
    o.append(txt(X(ip) - 10, Y(P[ip]) + 4, 'peak', 12, G, 'end', 700))
    o.append(txt(X0 + 10, top + 20, 'performance = fitness − fatigue', 13, G, 'start', 700))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    # weekly load bars
    lmax = max(weeks)
    for k, w in enumerate(weeks):
        h = w / lmax * (lb - lt - 6)
        col = ACCL if k in easy else '#cfcfcf'
        o.append(f'<rect x="{X(7 * k) + 3:.1f}" y="{lb - h:.1f}" width="{X(7) - X(0) - 6:.1f}" height="{h:.1f}" fill="{col}" stroke="{G}" stroke-width="1"/>')
        o.append(txt(X(7 * k + 3.5), lb + 17, str(k + 1), 11, G, 'middle'))
    o.append(line(X0, lb, X1, lb, G, 1.4))
    o.append(txt(X0 - 14, (lt + lb) / 2, 'load', 12, G, 'middle', 700, rot=-90))
    o.append(txt((X0 + X1) / 2, lb + 37, 'week', 12, G, 'middle', 700))
    o.append(txt(X(7 * 3.5), 30, 'easy week', 11, '#777', 'middle'))
    o.append(txt(X(7 * 7.5), 30, 'easy week', 11, '#777', 'middle'))
    o.append(txt(X(7 * 12), 30, 'taper', 12, G, 'middle', 700))
    write('fig-1.svg', 700, 460, '\n'.join(o) + '\n', DIR5)


if __name__ == '__main__':
    load_fig1()
    fig1()
    end_fig1()
    neural_fig1()
    hyp_fig1()
