"""Figures for 'Heart rate variability'.
Run from the repo root: python3 tools/fig_hrv.py
  -> posts/heart-rate-variability/fig-1.svg  (ECG strip with RR intervals + tachogram with breathing; synthetic RR:
     1000 ms mean, respiratory sinus arrhythmia 0.25 Hz +-55 ms, baroreflex wave 0.1 Hz +-20 ms,
     slow waves 0.012 Hz +-45 ms and 0.035 Hz +-30 ms, noise 12 ms)
  -> posts/heart-rate-variability/fig-2.svg  (Poincare plot of 5 min of the same synthetic series, SD1 and SD2)
  -> posts/heart-rate-variability/fig-3.svg  (DFA alpha1 vs intensity in an incremental test, schematic stage values
     around a smooth curve; 0.75 and 0.5 mark the first and second threshold estimates)"""
import math
import random

DIR = 'posts/heart-rate-variability/'
ACC = '#b8648a'
ACCL = '#f3d7e3'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.5" markerHeight="3.5" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def breath(t):
    """Breathing phase signal, +1 = mid-inhalation."""
    return math.sin(2 * math.pi * 0.25 * t)


def rr_series(n, seed=3):
    """Beat times (s) and RR intervals (ms). Inhalation shortens the interval."""
    rnd = random.Random(seed)
    t, times, rrs = 0.0, [0.0], []
    for _ in range(n):
        rr = (1000 - 55 * breath(t + 0.5) + 20 * math.sin(2 * math.pi * 0.1 * t + 1)
              + 45 * math.sin(2 * math.pi * 0.012 * t) + 30 * math.sin(2 * math.pi * 0.035 * t + 2) + rnd.gauss(0, 12))
        t += rr / 1000
        times.append(t)
        rrs.append(rr)
    return times, rrs


def beat(t):
    """One ECG beat, R peak at t = 0 (mV)."""
    waves = [(-0.15, 0.15, 0.025), (-0.028, -0.10, 0.008), (0.0, 1.20, 0.010), (0.025, -0.25, 0.010),
             (0.25, 0.30, 0.045)]
    return sum(a * math.exp(-((t - c) ** 2) / (2 * s * s)) for c, a, s in waves)


def fig1():
    o = []
    times, rrs = rr_series(40)
    T1 = 15.0
    X0, PX = 90, 42
    X = lambda t: X0 + t * PX
    # ECG strip
    Y0, PY = 95, 50
    peaks = [t + 0.4 for t in times]
    ts = [i * 0.004 for i in range(int(T1 / 0.004) + 1)]
    ecg = [sum(beat(t - p) for p in peaks if abs(t - p) < 0.6) for t in ts]
    o.append(f'<path d="{path([(X(t), Y0 - v * PY) for t, v in zip(ts, ecg)])}" fill="none" stroke="{G}" stroke-width="1.8" '
             f'stroke-linejoin="round"/>')
    o.append(txt(X0 - 12, Y0 - 20, 'ECG', 13, G, 'end', 700))
    k = 0
    while peaks[k + 1] < T1:
        a, b = X(peaks[k]), X(peaks[k + 1])
        y = Y0 + 32 + (k % 2) * 0
        o.append(line(a + 2, y, b - 2, y, ACC, 1.4, ' marker-start="url(#aa)" marker-end="url(#aa)"'))
        o.append(txt((a + b) / 2, y + 16, f'{rrs[k]:.0f}', 11, ACC, 'middle', 600))
        k += 1
    o.append(txt(X0 - 12, Y0 + 40, 'RR (ms)', 12, ACC, 'end', 700))
    # tachogram
    top, bot = 175, 335
    lo, hi = 860, 1140
    Y = lambda v: bot - (v - lo) / (hi - lo) * (bot - top)
    # breathing: shade inhalations
    t = 0.0
    while t < T1:
        t2 = min(t + 2.0, T1)
        o.append(f'<rect x="{X(t):.1f}" y="{top}" width="{X(t2) - X(t):.1f}" height="{bot - top}" fill="{ACCL}" opacity="0.6"/>')
        t += 4.0
    for x0 in (0.0, 4.0, 8.0, 12.0):
        o.append(txt(X(x0 + 1), top + 16, 'inhale', 11, ACC, 'middle', 600))
        if x0 + 3.5 < T1:
            o.append(txt(X(x0 + 3), top + 16, 'exhale', 11, '#999', 'middle', 600))
    pts = [(X(peaks[k + 1]), Y(rrs[k])) for k in range(len(rrs)) if peaks[k + 1] <= T1]
    o.append(f'<path d="{path(pts)}" fill="none" stroke="{G}" stroke-width="2"/>')
    for x, y in pts:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{ACC}"/>')
    o.append(f'<rect x="{X0}" y="{top}" width="{X(T1) - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for v in (900, 1000, 1100):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(txt(X0 - 52, (top + bot) / 2, 'RR interval (ms)', 12, G, 'middle', 700, rot=-90))
    for s in range(0, 16, 5):
        o.append(line(X(s), bot, X(s), bot + 5, G, 1.5))
        o.append(txt(X(s), bot + 20, str(s), 12, G, 'middle'))
    o.append(txt((X0 + X(T1)) / 2, bot + 40, 'time (s)', 12, G, 'middle', 700))
    write('fig-1.svg', 740, int(bot + 52), '\n'.join(o) + '\n')


def fig2():
    o = []
    _, rrs = rr_series(300)
    xs, ys = rrs[:-1], rrs[1:]
    n = len(xs)
    d = [(b - a) / math.sqrt(2) for a, b in zip(xs, ys)]
    s = [(b + a) / math.sqrt(2) for a, b in zip(xs, ys)]
    md, ms = sum(d) / n, sum(s) / n
    sd1 = math.sqrt(sum((v - md) ** 2 for v in d) / n)
    sd2 = math.sqrt(sum((v - ms) ** 2 for v in s) / n)
    cx = cy = ms / math.sqrt(2)
    lo, hi = 820, 1180
    X0, X1, Y1, Y0 = 110, 470, 30, 390
    X = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    Y = lambda v: Y0 - (v - lo) / (hi - lo) * (Y0 - Y1)
    o.append(line(X(lo), Y(lo), X(hi), Y(hi), '#aaa', 1.4, ' stroke-dasharray="5 4"'))
    for a, b in zip(xs, ys):
        o.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="3.2" fill="{G}" opacity="0.55"/>')
    # ellipse: SD2 along the identity line, SD1 across it (2 SD half-axes)
    sc = (X1 - X0) / (hi - lo)
    o.append(f'<ellipse cx="{X(cx):.1f}" cy="{Y(cy):.1f}" rx="{2 * sd2 * sc:.1f}" ry="{2 * sd1 * sc:.1f}" '
             f'transform="rotate(-45 {X(cx):.1f} {Y(cy):.1f})" fill="none" stroke="{ACC}" stroke-width="2.2"/>')
    u = 1 / math.sqrt(2)
    ex, ey = X(cx), Y(cy)
    l2, l1 = 2 * sd2 * sc, 2 * sd1 * sc
    o.append(line(ex, ey, ex + l2 * u, ey - l2 * u, ACC, 2.5, ' marker-end="url(#aa)"'))
    o.append(line(ex, ey, ex - l1 * u, ey - l1 * u, ACC, 2.5, ' marker-end="url(#aa)"'))
    o.append(f'<g stroke="#fff" stroke-width="4" paint-order="stroke">')
    o.append(txt(ex + l2 * u + 8, ey - l2 * u - 4, 'SD2', 14, ACC, 'start', 700))
    o.append(txt(ex - l1 * u - 6, ey - l1 * u - 6, 'SD1', 14, ACC, 'end', 700))
    o.append('</g>')
    o.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for v in (900, 1000, 1100):
        o.append(line(X(v), Y0, X(v), Y0 + 5, G, 1.5))
        o.append(txt(X(v), Y0 + 20, str(v), 12, G, 'middle'))
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(txt((X0 + X1) / 2, Y0 + 42, 'RR interval n (ms)', 12, G, 'middle', 700))
    o.append(txt(X0 - 52, (Y0 + Y1) / 2, 'RR interval n + 1 (ms)', 12, G, 'middle', 700, rot=-90))
    # notes
    nx = 505
    o.append(txt(nx, 70, 'Each point is one interval', 12, G, 'start', 700))
    o.append(txt(nx, 86, 'plotted against the next', 12, '#777'))
    o.append(txt(nx, 140, f'SD1 ≈ {sd1:.0f} ms', 13, ACC, 'start', 700))
    o.append(txt(nx, 156, 'width across the line:', 12, '#777'))
    o.append(txt(nx, 172, 'beat-to-beat variation', 12, '#777'))
    o.append(txt(nx, 226, f'SD2 ≈ {sd2:.0f} ms', 13, ACC, 'start', 700))
    o.append(txt(nx, 242, 'length along the line:', 12, '#777'))
    o.append(txt(nx, 258, 'slower variation', 12, '#777'))
    o.append(txt(nx, 312, 'Dashed line: two', 12, '#777'))
    o.append(txt(nx, 328, 'successive intervals equal', 12, '#777'))
    write('fig-2.svg', 700, 450, '\n'.join(o) + '\n')
    return sd1, sd2


def fig3():
    o = []
    X0, X1, Y1, Y0 = 90, 640, 30, 330
    X = lambda p: X0 + p / 100 * (X1 - X0)
    lo, hi = 0.2, 1.3
    Y = lambda v: Y0 - (v - lo) / (hi - lo) * (Y0 - Y1)
    a1 = lambda p: 0.38 + 0.67 / (1 + math.exp((p - 60) / 14))
    # thresholds where the curve crosses 0.75 and 0.5
    inv = lambda v: 60 + 14 * math.log(0.67 / (v - 0.38) - 1)
    p1, p2 = inv(0.75), inv(0.5)
    o.append(f'<rect x="{X(p1):.1f}" y="{Y1}" width="{X(p2) - X(p1):.1f}" height="{Y0 - Y1}" fill="{ACCL}" opacity="0.5"/>')
    for v, p in ((0.75, p1), (0.5, p2)):
        o.append(line(X0, Y(v), X1, Y(v), '#999', 1.3, ' stroke-dasharray="6 4"'))
        o.append(line(X(p), Y(v), X(p), Y0, ACC, 1.6, ' stroke-dasharray="4 3"'))
    o.append(f'<path d="{path([(X(p), Y(a1(p))) for p in range(0, 101)])}" fill="none" stroke="{G}" stroke-width="3"/>')
    rnd = random.Random(7)
    for p in range(5, 100, 9):
        o.append(f'<circle cx="{X(p):.1f}" cy="{Y(a1(p) + rnd.gauss(0, 0.04)):.1f}" r="5" fill="{ACC}"/>')
    o.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for v in (0.25, 0.5, 0.75, 1.0, 1.25):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, f'{v:g}', 12, G, 'end'))
    o.append(txt(X0 - 50, (Y0 + Y1) / 2, 'DFA α1', 13, G, 'middle', 700, rot=-90))
    o.append(txt(X(p1), Y0 + 20, 'first threshold', 12, ACC, 'middle', 700))
    o.append(txt(X(p2), Y0 + 20, 'second threshold', 12, ACC, 'middle', 700))
    o.append(txt((X0 + X1) / 2, Y0 + 46, 'exercise intensity (incremental test) →', 12, G, 'middle', 700))
    o.append(txt(X1 - 8, Y(0.75) - 7, 'α1 = 0.75', 12, '#777', 'end', 600))
    o.append(txt(X1 - 8, Y(0.5) - 7, 'α1 = 0.5', 12, '#777', 'end', 600))
    o.append(txt(X(4), Y(0.86), 'correlated, fractal-like', 12, '#777', 'start', 600))
    o.append(txt(X(4), Y(0.86) + 15, 'variation at low intensity', 12, '#777', 'start', 600))
    o.append(txt(X(97), Y(0.4) + 26, 'close to random variation', 12, '#777', 'end', 600))
    write('fig-3.svg', 680, 390, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    print('SD1, SD2:', fig2())
    fig3()
