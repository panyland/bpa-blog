"""Figures for 'Electromyography explained'.
Run from the repo root: python3 tools/fig_emg.py
  -> posts/electromyography-explained/fig-1.svg  (MUAP trains summing into the interference pattern)
  -> posts/electromyography-explained/fig-2.svg  (bipolar electrodes, travelling action potential, differential signal)
  -> posts/electromyography-explained/fig-3.svg  (EMG power spectrum, rested vs fatigued)
  -> posts/electromyography-explained/fig-4.svg  (raw, rectified, linear envelope with onset)
Schematic model: the potential seen by one electrode is a Gaussian of the distance to the
depolarised zone (spatial SD 3 mm); bipolar signal = E1 − E2 with d = 20 mm.
Spectrum: Gaussian MUAP × bipolar term sin²(π f d / CV) × tissue low-pass (180 Hz),
averaged over CV 3–5 m/s; fatigue = CV × 0.7."""
import math
import random

DIR = 'posts/electromyography-explained/'
ACC = '#8a73b8'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


# ---------------- Figure 2: bipolar recording ----------------
def fig2():
    W, H = 780, 545
    E1, E2 = 300, 460          # electrode x (160 px = 20 mm)
    XM = (E1 + E2) / 2
    SKIN, FY = 160, 218        # skin line, fibre centre
    SIG = 34                   # spatial SD in px
    TY, AMP = 372, 62          # trace baseline, amplitude
    g = lambda x, c: math.exp(-((x - c) / SIG) ** 2 / 2)
    v = lambda x: g(x, E1) - g(x, E2)
    o = []
    # amplifier
    ax, ay = 380, 62
    o.append(f'<path d="M{ax-34},{ay-30} L{ax-34},{ay+30} L{ax+30},{ay} z" fill="#fff" stroke="{G}" stroke-width="2.5" stroke-linejoin="round"/>')
    o.append(f'<text x="{ax-27}" y="{ay-9}" {FONT} font-size="16" fill="{G}">+</text>')
    o.append(f'<text x="{ax-26}" y="{ay+21}" {FONT} font-size="16" fill="{G}">−</text>')
    o.append(f'<polyline points="{E1},{SKIN-8} {E1},{ay-14} {ax-34},{ay-14}" fill="none" stroke="{G}" stroke-width="2"/>')
    o.append(f'<polyline points="{E2},{SKIN-8} {E2},{ay+40} {ax-50},{ay+40} {ax-50},{ay+14} {ax-34},{ay+14}" fill="none" stroke="{G}" stroke-width="2"/>')
    o.append(f'<line x1="{ax+30}" y1="{ay}" x2="{ax+90}" y2="{ay}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    # skin, fat, fibre
    o.append(f'<rect x="60" y="{SKIN}" width="680" height="28" fill="#f3f3f3"/>')
    o.append(f'<line x1="60" y1="{SKIN}" x2="740" y2="{SKIN}" stroke="#999" stroke-width="2"/>')
    o.append(f'<rect x="80" y="{FY-11}" width="640" height="22" rx="11" fill="#fff" stroke="{G}" stroke-width="2.5"/>')
    # endplate + nerve
    o.append(f'<path d="M110,{FY+60} C112,{FY+40} 118,{FY+24} 122,{FY+12}" fill="none" stroke="{G}" stroke-width="2"/>')
    o.append(f'<ellipse cx="122" cy="{FY+12}" rx="7" ry="4" fill="{G}"/>')
    # action potential (depolarised zone) at three positions
    for x, op, lab in ((E1, 1, '1'), (XM, 0.45, '2'), (E2, 0.2, '3')):
        o.append(f'<ellipse cx="{x}" cy="{FY}" rx="{SIG*1.2:.0f}" ry="9" fill="{ACC}" fill-opacity="{op}"/>')
        o.append(f'<circle cx="{x}" cy="{FY+34}" r="10" fill="#fff" stroke="{ACC}" stroke-width="1.8"/>'
                 f'<text x="{x}" y="{FY+39}" text-anchor="middle" {FONT} font-size="13" font-weight="600" fill="{ACC}">{lab}</text>')
    o.append(f'<line x1="{E2+60}" y1="{FY+34}" x2="{E2+130}" y2="{FY+34}" stroke="{ACC}" stroke-width="2.5" marker-end="url(#aa)"/>')
    # electrodes
    for x, lab in ((E1, 'E1'), (E2, 'E2')):
        o.append(f'<rect x="{x-16}" y="{SKIN-10}" width="32" height="10" rx="3" fill="{G}"/>')
        o.append(f'<text x="{x+22}" y="{SKIN-14}" {FONT} font-size="14" font-weight="600" fill="{G}">{lab}</text>')
    # spacing
    o.append(f'<line x1="{E1}" y1="{SKIN-34}" x2="{E2}" y2="{SKIN-34}" stroke="{G}" stroke-width="1.5" marker-start="url(#ag)" marker-end="url(#ag)" stroke-dasharray="0"/>')
    # trace, aligned with the position of the action potential
    for x in (E1, XM, E2):
        o.append(f'<line x1="{x}" y1="{FY+48}" x2="{x}" y2="{TY+AMP+40}" stroke="#ccc" stroke-width="1.2" stroke-dasharray="3 4"/>')
    o.append(f'<line x1="80" y1="{TY}" x2="728" y2="{TY}" stroke="#bbb" stroke-width="1.5"/>')
    slow = lambda x: v((x - XM) / 1.6 + XM)
    xs = [80 + i for i in range(641)]
    o.append(f'<path d="{path([(x, TY - AMP * slow(x)) for x in xs])}" fill="none" stroke="{ACC}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    o.append(f'<path d="{path([(x, TY - AMP * v(x)) for x in xs])}" fill="none" stroke="{G}" stroke-width="3.2" stroke-linejoin="round"/>')
    o.append(f'<line x1="80" y1="{TY+AMP+76}" x2="728" y2="{TY+AMP+76}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    t = f'<g {FONT} font-size="14" fill="{G}">'
    t += f'<text x="{(E1+E2)/2}" y="{SKIN-42}" text-anchor="middle" font-size="13">d = 20 mm</text>'
    t += f'<text x="{ax+96}" y="{ay+5}">E1 − E2</text>'
    t += f'<text x="{ax-60}" y="{ay-36}" text-anchor="middle" font-size="13" fill="#888">differential amplifier</text>'
    t += f'<text x="70" y="{SKIN+19}" font-size="12" fill="#888">skin and fat</text>'
    t += f'<text x="80" y="{FY-20}" font-size="12" fill="#888">muscle fibre</text>'
    t += f'<text x="132" y="{FY+62}" font-size="12" fill="#888">neuromuscular junction</text>'
    t += f'<text x="{E2+136}" y="{FY+39}" font-size="13" fill="{ACC}">CV ≈ 4 m/s</text>'
    t += f'<text x="{E1}" y="{TY-AMP-10}" text-anchor="middle">positive phase</text>'
    t += f'<text x="{E2}" y="{TY+AMP+22}" text-anchor="middle">negative phase</text>'
    t += f'<text x="{E2+50}" y="{TY-36}" font-size="13" fill="{ACC}">slower conduction:</text>'
    t += f'<text x="{E2+50}" y="{TY-19}" font-size="13" fill="{ACC}">longer potential</text>'
    t += f'<text x="728" y="{TY+AMP+98}" text-anchor="end">Time</text>'
    t += f'<text x="{(E1+E2)/2}" y="{TY+AMP+60}" text-anchor="middle" font-size="13">Δt = d / CV ≈ 5 ms</text>'
    t += f'<line x1="{E1}" y1="{TY+AMP+40}" x2="{E2}" y2="{TY+AMP+40}" stroke="{G}" stroke-width="1.5" marker-start="url(#ag)" marker-end="url(#ag)"/>'
    t += '</g>'
    write('fig-2.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


# ---------------- Figure 3: spectrum ----------------
def P(f, cv, sx=0.003, d=0.02, fc=180):
    st = sx / cv
    return math.exp(-(2 * math.pi * f * st) ** 2) * math.sin(math.pi * f * d / cv) ** 2 / (1 + (f / fc) ** 2)


def spectrum(k):
    s = [sum(P(f, cv * k) for cv in [3 + 0.25 * i for i in range(9)]) for f in range(0, 401)]
    m = max(s)
    s = [x / m for x in s]
    tot, c = sum(s), 0
    for f, x in enumerate(s):
        c += x
        if c >= tot / 2:
            return s, f


def fig3():
    W, H = 720, 360
    X0, X1, YB, YT = 90, 680, 290, 60
    FMAX = 400
    X = lambda f: X0 + (X1 - X0) * f / FMAX
    Y = lambda p: YB - (YB - YT) * p
    o = []
    o.append(f'<rect x="{X(5):.1f}" y="{YT-10}" width="{X(40)-X(5):.1f}" height="{YB-YT+10}" fill="#eee"/>')
    (s0, m0), (s1, m1) = spectrum(1), spectrum(0.7)
    o.append(f'<path d="{path([(X(f), Y(p)) for f, p in enumerate(s1)])}" fill="none" stroke="{ACC}" stroke-width="3" stroke-dasharray="8 5"/>')
    o.append(f'<path d="{path([(X(f), Y(p)) for f, p in enumerate(s0)])}" fill="none" stroke="{G}" stroke-width="3.2"/>')
    for m, col, yl in ((m0, G, Y(1.08)), (m1, ACC, Y(1.08))):
        o.append(f'<line x1="{X(m):.1f}" y1="{YB}" x2="{X(m):.1f}" y2="{YT:.1f}" stroke="{col}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    o.append(f'<line x1="{X0}" y1="{YB}" x2="{X1+10}" y2="{YB}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    o.append(f'<line x1="{X0}" y1="{YB}" x2="{X0}" y2="{YT-30}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    t = f'<g {FONT} font-size="13" fill="{G}">'
    for f in range(0, 401, 100):
        t += f'<line x1="{X(f):.1f}" y1="{YB}" x2="{X(f):.1f}" y2="{YB+5}" stroke="{G}" stroke-width="2"/><text x="{X(f):.1f}" y="{YB+21}" text-anchor="middle">{f}</text>'
    t += f'<text x="{X1+10}" y="{YB+44}" text-anchor="end" font-size="14">Frequency (Hz)</text>'
    t += f'<text x="{X0-14}" y="{(YB+YT)/2}" text-anchor="middle" font-size="14" transform="rotate(-90 {X0-14} {(YB+YT)/2})">Power</text>'
    lx, ly = X(250), Y(0.85)
    t += f'<line x1="{lx}" y1="{ly-5}" x2="{lx+34}" y2="{ly-5}" stroke="{G}" stroke-width="3.2"/>'
    t += f'<text x="{lx+44}" y="{ly}">rested, median {m0} Hz</text>'
    t += f'<line x1="{lx}" y1="{ly+19}" x2="{lx+34}" y2="{ly+19}" stroke="{ACC}" stroke-width="3" stroke-dasharray="8 5"/>'
    t += f'<text x="{lx+44}" y="{ly+24}" fill="{ACC}">fatigued, median {m1} Hz</text>'
    t += f'<text x="{lx}" y="{ly+50}" font-size="12" fill="#888">dotted lines: median frequency</text>'
    t += f'<text x="{X(22):.1f}" y="{YT-16}" text-anchor="middle" font-size="12" fill="#888">firing rates</text>'
    t += f'<text x="{X(22):.1f}" y="{YT-2}" text-anchor="middle" font-size="12" fill="#888">5–40 Hz</text>'
    t += '</g>'
    write('fig-3.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


# ---------------- Figure 1: MUAP trains ----------------
def muap(t, tau):
    u = t / tau
    return -u * math.exp(0.5 - u * u / 2) if abs(u) < 6 else 0.0


def train(rate, tau, amp, rnd, T):
    times, t = [], rnd.uniform(0, 1 / rate)
    while t < T:
        times.append(t)
        t += (1 / rate) * rnd.uniform(0.85, 1.15)
    return [(t0, tau, amp) for t0 in times]


def render(events, ts):
    out = []
    for t in ts:
        v = 0.0
        for t0, tau, a in events:
            if abs(t - t0) < 6 * tau:
                v += a * muap(t - t0, tau)
        out.append(v)
    return out


def fig1():
    W, H = 760, 470
    X0, X1 = 150, 730
    T = 0.25
    ts = [i * 0.000125 for i in range(int(T / 0.000125) + 1)]
    X = lambda t: X0 + (X1 - X0) * t / T
    rnd = random.Random(11)
    units = [('MU 1 (small)', 9, 0.0012, 0.35), ('MU 2', 13, 0.0015, 0.6), ('MU 3 (large)', 17, 0.0018, 1.0)]
    o = []
    allev = []
    for k, (name, rate, tau, amp) in enumerate(units):
        ev = train(rate, tau, amp, rnd, T)
        allev += ev
        y0 = 60 + 70 * k
        sig = render(ev, ts)
        o.append(f'<line x1="{X0}" y1="{y0}" x2="{X1}" y2="{y0}" stroke="#e4e4e4" stroke-width="1"/>')
        o.append(f'<path d="{path([(X(t), y0 - 26 * v) for t, v in zip(ts, sig)])}" fill="none" stroke="{G}" stroke-width="1.6"/>')
        o.append(f'<text x="{X0-14}" y="{y0+5}" text-anchor="end" {FONT} font-size="13" fill="{G}">{name}</text>')
    o.append(f'<text x="{X0-14}" y="{60+70*3+5}" text-anchor="end" {FONT} font-size="13" fill="#888">+ many more units</text>')
    o.append(f'<text x="{(X0+X1)/2}" y="{60+70*3+5}" text-anchor="middle" {FONT} font-size="20" fill="#888">⋮</text>')
    for _ in range(30):
        allev += train(rnd.uniform(8, 25), rnd.uniform(0.0011, 0.002), rnd.uniform(0.2, 1.0), rnd, T)
    sig = render(allev, ts)
    m = max(abs(v) for v in sig)
    ys = 380
    o.append(f'<line x1="{X0}" y1="{ys}" x2="{X1}" y2="{ys}" stroke="#e4e4e4" stroke-width="1"/>')
    o.append(f'<path d="{path([(X(t), ys - 55 * v / m) for t, v in zip(ts, sig)])}" fill="none" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(f'<text x="{X0-14}" y="{ys-4}" text-anchor="end" {FONT} font-size="13" font-weight="600" fill="{ACC}">EMG signal</text>')
    o.append(f'<text x="{X0-14}" y="{ys+13}" text-anchor="end" {FONT} font-size="12" fill="{ACC}">(sum of all)</text>')
    o.append(f'<line x1="{X0}" y1="{H-28}" x2="{X0 + (X1-X0)*0.05/T:.1f}" y2="{H-28}" stroke="{G}" stroke-width="2.5"/>')
    o.append(f'<text x="{X0}" y="{H-10}" {FONT} font-size="12" fill="{G}">50 ms</text>')
    write('fig-1.svg', W, H, '\n'.join(o) + '\n')


# ---------------- Figure 4: processing chain ----------------
def fig4():
    W, H = 760, 520
    X0, X1 = 150, 730
    FS, T = 2000, 2.0
    n = int(FS * T)
    X = lambda i: X0 + (X1 - X0) * i / n
    rnd = random.Random(5)
    env = lambda t: 0.04 + (1 / (1 + math.exp(-(t - 0.55) / 0.03))) * (1 / (1 + math.exp((t - 1.45) / 0.06))) * (0.6 + 0.4 * math.sin(math.pi * (t - 0.5) / 1.0) ** 2)
    white = [rnd.gauss(0, 1) for _ in range(n + 40)]
    ker = [muap((k - 20) / FS, 0.0018) for k in range(41)]
    raw = [env(i / FS) * sum(white[i + k] * ker[k] for k in range(41)) for i in range(n)]
    m = max(abs(v) for v in raw)
    raw = [v / m for v in raw]
    rect = [abs(v) for v in raw]
    # 2nd-order Butterworth low-pass 6 Hz, forward and backward
    fc = 6
    w = math.tan(math.pi * fc / FS)
    k1 = math.sqrt(2) * w
    k2 = w * w
    a0 = k2 / (1 + k1 + k2)
    a1, a2 = 2 * a0, a0
    b1 = 2 * a0 * (1 / k2 - 1)
    b2 = 1 - (a0 + a1 + a2 + b1)

    def lp(x):
        y = [x[0]] * len(x)
        for i in range(2, len(x)):
            y[i] = a0 * x[i] + a1 * x[i - 1] + a2 * x[i - 2] + b1 * y[i - 1] + b2 * y[i - 2]
        return y
    envl = lp(lp(rect)[::-1])[::-1]
    base = sum(envl[:600]) / 600
    sd = (sum((v - base) ** 2 for v in envl[:600]) / 600) ** 0.5
    thr = base + 0.08 * max(envl)
    onset = next(i for i, v in enumerate(envl) if v > thr)
    o = []
    rows = [('Raw EMG', 100, raw, 62, G, 1.0), ('Rectified', 250, rect, 100, G, 1.0)]
    for name, y0, sig, sc, col, sw in rows:
        step = 2
        o.append(f'<line x1="{X0}" y1="{y0}" x2="{X1}" y2="{y0}" stroke="#e4e4e4" stroke-width="1"/>')
        o.append(f'<path d="{path([(X(i), y0 - sc * sig[i]) for i in range(0, n, step)])}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        o.append(f'<text x="{X0-14}" y="{y0+5 if name == "Raw EMG" else y0-20}" text-anchor="end" {FONT} font-size="13" font-weight="600" fill="{G}">{name}</text>')
    y0 = 420
    sc = 100 / max(envl)
    o.append(f'<line x1="{X0}" y1="{y0}" x2="{X1}" y2="{y0}" stroke="#e4e4e4" stroke-width="1"/>')
    o.append(f'<path d="{path([(X(i), y0 - sc * 0.55 * rect[i] * max(envl) / max(rect) * 1.4) for i in range(0, n, 2)])}" fill="none" stroke="#ddd" stroke-width="1"/>')
    o.append(f'<line x1="{X0}" y1="{y0 - sc*thr:.1f}" x2="{X1}" y2="{y0 - sc*thr:.1f}" stroke="{G}" stroke-width="1.5" stroke-dasharray="6 5"/>')
    o.append(f'<path d="{path([(X(i), y0 - sc * envl[i]) for i in range(0, n, 4)])}" fill="none" stroke="{ACC}" stroke-width="3.2"/>')
    o.append(f'<line x1="{X(onset):.1f}" y1="{y0+12}" x2="{X(onset):.1f}" y2="{40}" stroke="{ACC}" stroke-width="1.5" stroke-dasharray="3 4"/>')
    t = f'<g {FONT} font-size="13" fill="{G}">'
    t += f'<text x="{X0-14}" y="{y0-20}" text-anchor="end" font-weight="600" fill="{ACC}">Linear envelope</text>'
    t += f'<text x="{X0-14}" y="{y0-3}" text-anchor="end" font-size="12" fill="#888">low-pass 6 Hz</text>'
    t += f'<text x="{X1}" y="{y0 - sc*thr - 7:.1f}" text-anchor="end" font-size="12">threshold</text>'
    t += f'<text x="{X(onset)+6:.1f}" y="{y0+26}" fill="{ACC}" font-size="12">onset</text>'
    t += f'<line x1="{X0}" y1="{H-28}" x2="{X(FS*0.5):.1f}" y2="{H-28}" stroke="{G}" stroke-width="2.5"/>'
    t += f'<text x="{X0}" y="{H-10}" font-size="12">0.5 s</text>'
    t += '</g>'
    write('fig-4.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


fig1()
fig2()
fig3()
fig4()
