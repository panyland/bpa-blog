"""Figures for the Part 9 post 'Video motion analysis'.
Run from the repo root: python3 tools/fig_motion.py
  -> fig-1.svg  Motion capture pipeline (flow diagram)
  -> fig-2.svg  Projection and triangulation: three cameras, image planes, rays meeting at a marker
  -> fig-3.svg  Top view of a running lab: runway, two force plates, capture volume, 12 cameras, L-frame, wand path
  -> fig-4.svg  Pelvis marker over one running stride (0.72 s, two steps of 0.36 s, stance 0.25 s), sampled at
                200 Hz with 1 mm Gaussian noise. True vertical acceleration: stance A sin(pi t/Ts) - g plus an
                impact bump (15 m/s2, sd 8 ms, at 25 ms), flight -g; A set so the step impulse balances.
                Raw = central differences of noisy samples; filtered = 2nd-order 6 Hz Butterworth run forwards
                and backwards, then central differences.
  -> fig-5.svg  Front view of a lower-body marker set with joint centres and segment frames
  -> fig-6.svg  Knee joint coordinate system: three rotations of the shank relative to the thigh (oblique view)
  -> fig-7.svg  Inverse kinematics in one frame: model vs measured markers on a linked leg
  -> fig-8.svg  Schematic sagittal hip, knee and ankle angles over a running stride (~4 m/s), toe-off at 38 %;
                periodic Catmull-Rom through key points, then circular Gaussian smoothing (sd 2.5 %)"""

import math
import random

DIR = 'posts/video-motion-analysis/'
ACC = '#5d7189'
ACCL = '#dfe5ec'
ACCT = '#4d5f75'
G = '#444'
LG = '#bbb'
FONT = 'font-family="Open Sans, sans-serif"'


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None, italic=False):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    i = ' font-style="italic"' if italic else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{i}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def circ(x, y, r, fill=G, stroke='none', w=1.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'


def poly(pts, fill='none', stroke=G, w=1.5, close=True, extra=''):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + (' Z' if close else '')
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"{extra}/>'


def defs():
    m = ''
    for name, col in (('ag', G), ('aa', ACC)):
        m += (f'<marker id="{name}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" '
              f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
    return f'<defs>{m}</defs>\n'


def arrow(x1, y1, x2, y2, col=G, w=1.8, mk='ag', extra=''):
    return line(x1, y1, x2, y2, col, w, f' marker-end="url(#{mk})"{extra}')


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{defs()}{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def unit(dx, dy):
    n = math.hypot(dx, dy)
    return dx / n, dy / n


def camera(cx, cy, ang, s=1.0, col=G, fill='#fff'):
    """Camera body behind the projection centre (cx, cy), looking in direction ang (degrees)."""
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({ang:.1f}) scale({s})">'
            f'<rect x="-34" y="-11" width="24" height="22" rx="3" fill="{fill}" stroke="{col}" stroke-width="1.6"/>'
            f'<path d="M-10 -6 L0 -9 L0 9 L-10 6 Z" fill="{fill}" stroke="{col}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'</g>')


# ---------------------------------------------------------------- fig 1: pipeline
def icon(kind, cx, cy):
    o = []
    if kind == 'cam':
        o.append(camera(cx + 8, cy, 0, 0.9))
        o.append(line(cx + 10, cy, cx + 28, cy - 10, LG, 1.2, ' stroke-dasharray="3 3"'))
        o.append(line(cx + 10, cy, cx + 28, cy + 10, LG, 1.2, ' stroke-dasharray="3 3"'))
    elif kind == '2d':
        o.append(f'<rect x="{cx - 24}" y="{cy - 16}" width="48" height="32" rx="2" fill="#333" stroke="{G}"/>')
        for dx, dy in ((-12, -8), (4, -4), (-4, 6), (12, 8), (14, -10)):
            o.append(circ(cx + dx, cy + dy, 2.4, '#fff'))
    elif kind == '3d':
        a, b = 14, 7
        f = [(cx - a, cy - a + b), (cx + a - b, cy - a + b), (cx + a - b, cy + a), (cx - a, cy + a)]
        k = [(x + b, y - b) for x, y in f]
        o.append(poly(f, 'none', G, 1.3))
        o.append(poly([f[0], k[0], k[1], k[2], f[2]], 'none', G, 1.3, False))
        o.append(line(f[1][0], f[1][1], k[1][0], k[1][1], G, 1.3))
        o.append(circ(cx + 1, cy + 3, 3.4, ACC))
    elif kind == 'traj':
        pts = [(cx - 26 + i * 2, cy + 9 * math.sin(i * 0.33)) for i in range(27)]
        o.append(poly(pts, 'none', ACC, 2, False))
        for i in (0, 9, 18, 26):
            o.append(circ(*pts[i], 2.4, G))
    elif kind == 'seg':
        p = [(cx - 6, cy - 18), (cx + 6, cy - 2), (cx - 4, cy + 16), (cx + 12, cy + 18)]
        o.append(poly(p, 'none', G, 2.4, False))
        for x, y in p[:3]:
            o.append(circ(x, y, 3.2, '#fff', ACC, 1.6))
    elif kind == 'ik':
        p = [(cx - 6, cy - 18), (cx + 6, cy - 2), (cx - 4, cy + 16), (cx + 12, cy + 18)]
        o.append(poly(p, 'none', G, 2.4, False))
        for (x, y), (dx, dy) in zip(p, ((5, -3), (5, 4), (-6, 2), (2, 6))):
            o.append(line(x, y, x + dx, y + dy, ACC, 1.3))
            o.append(circ(x + dx, y + dy, 2.2, G))
    elif kind == 'ang':
        pts = [(cx - 26 + i * 2, cy + 6 - 12 * math.exp(-((i - 18) / 5) ** 2) - 4 * math.exp(-((i - 5) / 3) ** 2))
               for i in range(27)]
        o.append(line(cx - 27, cy + 15, cx + 27, cy + 15, G, 1.2))
        o.append(line(cx - 27, cy + 15, cx - 27, cy - 15, G, 1.2))
        o.append(poly(pts, 'none', ACC, 2.2, False))
    return '\n'.join(o)


def fig1():
    o = []
    steps = [('cam', 'Cameras', 'calibrated, around', 'the capture volume'),
             ('2d', '2D points', 'markers or keypoints', 'found in each image'),
             ('3d', '3D points', 'triangulated from', 'several cameras'),
             ('traj', 'Trajectories', 'labelled, gaps filled,', 'filtered'),
             ('seg', 'Segment model', 'landmarks, joint centres,', 'segment axes'),
             ('ik', 'Inverse kinematics', 'model fitted to', 'the markers'),
             ('ang', 'Joint angles', 'q(t), and its', 'derivatives')]
    bw, bh, gap, x0 = 142, 128, 30, 18
    rows = [(0, 4, 26), (4, 7, 210)]
    pos = []
    for a, b, y in rows:
        n = b - a
        xs = x0 if n == 4 else x0 + (bw + gap) / 2
        for k in range(n):
            pos.append((xs + k * (bw + gap), y))
    for i, ((kind, t, s1, s2), (x, y)) in enumerate(zip(steps, pos)):
        last = i == len(steps) - 1
        o.append(f'<rect x="{x:.1f}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="{ACCL if last else "#fff"}" '
                 f'stroke="{ACC if last else G}" stroke-width="1.6"/>')
        o.append(icon(kind, x + bw / 2, y + 34))
        o.append(txt(x + bw / 2, y + 78, t, 14, ACCT if last else G, 'middle', 700))
        o.append(txt(x + bw / 2, y + 97, s1, 11.5, G, 'middle'))
        o.append(txt(x + bw / 2, y + 112, s2, 11.5, G, 'middle'))
    for i in range(len(pos) - 1):
        (xa, ya), (xb, yb) = pos[i], pos[i + 1]
        if ya == yb:
            o.append(arrow(xa + bw + 3, ya + bh / 2, xb - 4, yb + bh / 2))
    xa, ya = pos[3]
    xb, yb = pos[4]
    ym = (ya + bh + yb) / 2
    o.append(poly([(xa + bw / 2, ya + bh + 3), (xa + bw / 2, ym), (xb + bw / 2, ym)], 'none', G, 1.8, False))
    o.append(arrow(xb + bw / 2, ym, xb + bw / 2, yb - 4))
    o.append(txt(x0, 368, 'marker-based and markerless systems differ mainly in the second step', 12, G, 'start',
                 italic=True))
    write('fig-1.svg', 700, 380, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 2: triangulation
def fig2():
    o = []
    M = (360, 250)
    cams = [((100, 130), 'camera 1'), ((600, 112), 'camera 2'), ((548, 430), 'camera 3')]
    d_img = 62
    for k, ((cx, cy), name) in enumerate(cams):
        ux, uy = unit(M[0] - cx, M[1] - cy)
        ang = math.degrees(math.atan2(uy, ux))
        px, py = cx + ux * d_img, cy + uy * d_img
        nx, ny = -uy, ux
        h = 30
        # ray
        o.append(line(cx, cy, M[0], M[1], ACC, 1.6))
        o.append(line(M[0], M[1], M[0] + ux * 120, M[1] + uy * 120, ACC, 1.4, ' stroke-dasharray="5 5"'))
        # image plane
        o.append(line(px - nx * h, py - ny * h, px + nx * h, py + ny * h, G, 2.4))
        o.append(camera(cx, cy, ang))
        o.append(circ(cx, cy, 3, G))
        o.append(circ(px, py, 4, ACC))
        lx, ly = (cx - ux * 40, cy - uy * 40 - 26) if k < 2 else (cx + 70, cy + 4)
        o.append(txt(lx, ly + 4, name, 13, G, 'middle', 700))
    # ghost points along camera 1 ray, beyond the marker
    (cx, cy), _ = cams[0]
    ux, uy = unit(M[0] - cx, M[1] - cy)
    for t in (-110, 60):
        gx, gy = M[0] + ux * t, M[1] + uy * t
        o.append(circ(gx, gy, 7, '#fff', LG, 1.6))
    gx, gy = M[0] + ux * -110, M[1] + uy * -110
    o.append(txt(gx - 4, gy + 30, 'other points on the same ray', 12, G, 'end'))
    o.append(txt(gx - 4, gy + 45, 'give the same image point', 12, G, 'end'))
    o.append(circ(M[0], M[1], 9, G))
    o.append(circ(M[0] - 3, M[1] - 3, 2.5, '#fff'))
    o.append(txt(M[0] - 16, M[1] + 30, 'marker', 13, G, 'middle', 700))
    # labels for camera 2 parts
    (cx, cy), _ = cams[1]
    ux, uy = unit(M[0] - cx, M[1] - cy)
    px, py = cx + ux * d_img, cy + uy * d_img
    o.append(txt(cx + 10, cy + 40, 'projection centre', 12, G, 'middle'))
    o.append(line(cx + 4, cy + 28, cx + 1, cy + 5, G, 1))
    o.append(txt(px - 38, py - 24, 'image plane', 12, G, 'end'))
    o.append(txt(px + 6, py + 46, 'image point', 12, ACCT, 'start', 700))
    o.append(line(px + 4, py + 34, px + 1, py + 7, ACC, 1))
    o.append(txt(20, 470, 'one camera gives a ray; two or more give the point where the rays cross', 12, G,
                 'start', italic=True))
    write('fig-2.svg', 700, 485, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 3: lab layout
def fig3():
    o = []
    S = 50
    X0, Y0 = 50, 30
    W, H = 12, 7.6
    X = lambda m: X0 + m * S
    Y = lambda m: Y0 + m * S
    o.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{W * S}" height="{H * S}" fill="#fafafa" stroke="{G}" stroke-width="2"/>')
    # runway
    ry0, ry1 = 3.2, 4.4
    o.append(f'<rect x="{X(0)}" y="{Y(ry0)}" width="{W * S}" height="{(ry1 - ry0) * S}" fill="#eee" stroke="{LG}"/>')
    # capture volume
    o.append(f'<rect x="{X(3.5)}" y="{Y(2.3)}" width="{5 * S}" height="{3 * S}" rx="6" fill="{ACCL}" '
             f'fill-opacity="0.55" stroke="{ACC}" stroke-width="1.6" stroke-dasharray="7 5"/>')
    # force plates
    fp = [(5.1, 3.5), (6.0, 3.5)]
    for x, y in fp:
        o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{0.9 * S}" height="{0.6 * S}" fill="#fff" stroke="{G}" stroke-width="1.6"/>')
    # L-frame at the corner of the first plate
    lx, ly = X(5.1), Y(4.1)
    o.append(poly([(lx, ly - 34), (lx, ly), (lx + 46, ly)], 'none', ACCT, 4, False,
                  ' stroke-linecap="round"'))
    for x, y in ((lx, ly - 34), (lx, ly - 14), (lx, ly), (lx + 46, ly)):
        o.append(circ(x, y, 3.6, G))
    # wand path
    pts = []
    for i in range(121):
        t = i / 120
        pts.append((X(3.8 + 4.4 * t), Y(3.8 + 1.15 * math.sin(t * math.pi * 5) * (0.75 + 0.25 * math.cos(t * 9)))))
    o.append(poly(pts, 'none', ACC, 1.5, False, ' stroke-dasharray="3 4"'))
    wx, wy = X(8.0), Y(2.9)
    o.append(line(wx - 20, wy + 14, wx + 20, wy - 14, G, 3, ' stroke-linecap="round"'))
    for t in (-1, 0, 1):
        o.append(circ(wx + 20 * t, wy - 14 * t, 4, G))
    # running direction
    o.append(arrow(X(0.5), Y(3.8), X(2.4), Y(3.8), G, 2))
    o.append(txt(X(0.5), Y(3.8) - 10, 'running direction', 12, G))
    # cameras around the volume
    cx0, cy0 = X(6), Y(3.8)
    cams = [(1.0, 0.6), (4.0, 0.4), (6.0, 0.35), (8.0, 0.4), (11.0, 0.6), (11.5, 3.8), (11.0, 7.0),
            (8.0, 7.2), (6.0, 7.25), (4.0, 7.2), (1.0, 7.0), (0.5, 3.0)]
    for mx, my in cams:
        x, y = X(mx), Y(my)
        ang = math.degrees(math.atan2(cy0 - y, cx0 - x))
        a = math.radians(ang)
        spread = math.radians(17)
        L = 80
        p1 = (x + L * math.cos(a - spread), y + L * math.sin(a - spread))
        p2 = (x + L * math.cos(a + spread), y + L * math.sin(a + spread))
        o.append(poly([(x, y), p1, p2], ACCL, 'none', 0, True, ' fill-opacity="0.8"'))
        o.append(camera(x + 6 * math.cos(a), y + 6 * math.sin(a), ang, 0.75, G, '#fff'))
    # labels
    o.append(txt(X(3.5) + 8, Y(2.3) + 18, 'capture volume', 12, ACCT, 'start', 700))
    o.append(txt(X(6.45), Y(5.0), 'force plates', 12, G, 'middle'))
    o.append(line(X(6.45), Y(5.0) - 13, X(6.45), Y(4.1) + 3, G, 1))
    o.append(txt(lx - 10, ly - 40, 'L-frame', 12, ACCT, 'end', 700))
    o.append(txt(wx + 26, wy - 18, 'wand', 12, G, 'start', 700))
    o.append(txt(X(8.6), Y(5.05), 'wand path', 12, ACCT, 'start'))
    o.append(txt(X(1.0) + 22, Y(0.6) + 32, 'camera', 12, G))
    o.append(txt(X(11.6), Y(ry0) - 6, 'runway', 12, G, 'end'))
    # scale bar
    o.append(line(X(0.4), Y(H) + 26, X(2.4), Y(H) + 26, G, 1.6))
    for m in (0.4, 2.4):
        o.append(line(X(m), Y(H) + 21, X(m), Y(H) + 31, G, 1.6))
    o.append(txt(X(2.4) + 8, Y(H) + 30, '2 m', 12, G))
    write('fig-3.svg', 700, int(Y(H) + 46), '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 4: noise and filtering
FS = 200.0
STEP, TS = 0.36, 0.25
GR = 9.81
IMP_A, IMP_T, IMP_SD = 15.0, 0.025, 0.008
A_ST = (GR * STEP - IMP_A * IMP_SD * math.sqrt(2 * math.pi)) * math.pi / (2 * TS)


def acc_true(t):
    ts = t % STEP
    a = -GR + IMP_A * math.exp(-0.5 * ((ts - IMP_T) / IMP_SD) ** 2)
    if ts < TS:
        a += A_ST * math.sin(math.pi * ts / TS)
    return a


def pelvis_signal(n_steps):
    """Integrate the true acceleration at 4 kHz; return dense t, a, v, y (y and v periodic, zero mean)."""
    dt = 1 / 4000
    N = int(round(n_steps * STEP / dt))
    t = [i * dt for i in range(N)]
    a = [acc_true(x) for x in t]
    v = [0.0]
    for i in range(1, N):
        v.append(v[-1] + 0.5 * (a[i] + a[i - 1]) * dt)
    per = int(round(STEP / dt))
    vm = sum(v[:per]) / per
    v = [x - vm for x in v]
    y = [0.0]
    for i in range(1, N):
        y.append(y[-1] + 0.5 * (v[i] + v[i - 1]) * dt)
    ym = sum(y[:per]) / per
    y = [x - ym for x in y]
    return t, a, v, y, dt


def biquad_lp(x, fc, fs):
    K = math.tan(math.pi * fc / fs)
    nrm = 1 / (1 + math.sqrt(2) * K + K * K)
    b0 = K * K * nrm
    b1, b2 = 2 * b0, b0
    a1 = 2 * (K * K - 1) * nrm
    a2 = (1 - math.sqrt(2) * K + K * K) * nrm
    y = []
    x1 = x2 = y1 = y2 = x[0]
    for xn in x:
        yn = b0 * xn + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1 = x1, xn
        y2, y1 = y1, yn
        y.append(yn)
    return y


def filtfilt(x, fc, fs):
    return biquad_lp(biquad_lp(x, fc, fs)[::-1], fc, fs)[::-1]


def cdiff(x, dt):
    return [None] + [(x[i + 1] - x[i - 1]) / (2 * dt) for i in range(1, len(x) - 1)] + [None]


def cdiff2(x, dt):
    return [None] + [(x[i + 1] - 2 * x[i] + x[i - 1]) / dt ** 2 for i in range(1, len(x) - 1)] + [None]


def fig4():
    random.seed(7)
    n_steps = 10
    t, a, v, y, dt = pelvis_signal(n_steps)
    k = int(round(1 / FS / dt))
    ts = t[::k]
    ys = y[::k]
    raw = [p + random.gauss(0, 0.001) for p in ys]
    flt = filtfilt(raw, 6.0, FS)
    D = 1 / FS
    vr, vf = cdiff(raw, D), cdiff(flt, D)
    ar, af = cdiff2(raw, D), cdiff2(flt, D)
    # show strides 4-5 (one stride = two steps), dense truth on the same window
    t0 = 4 * STEP
    t1 = t0 + 2 * STEP
    idx = [i for i, x in enumerate(ts) if t0 - 1e-9 <= x <= t1 + 1e-9]
    didx = [i for i, x in enumerate(t) if t0 <= x <= t1]
    PX0, PX1 = 110, 560
    PX = lambda x: PX0 + (x - t0) / (t1 - t0) * (PX1 - PX0)
    panels = [
        ('position', 'cm', -4, 4, 2, [(y, 100, 'true')], [(raw, 100, 'raw'), (flt, 100, 'flt')]),
        ('velocity', 'm/s', -1, 1, 0.5, [(v, 1, 'true')], [(vr, 1, 'raw'), (vf, 1, 'flt')]),
        ('acceleration, raw', 'm/s²', -400, 400, 200, [], [(ar, 1, 'raw')]),
        ('acceleration, filtered', 'm/s²', -20, 40, 20, [(a, 1, 'true')], [(af, 1, 'flt')]),
    ]
    o = []
    ph, pg, top = 92, 34, 40
    style = {'raw': (LG, 1.2, ''), 'flt': (ACC, 2.2, ''), 'true': (G, 1.3, ' stroke-dasharray="4 3"')}
    for p, (name, unit_, lo, hi, tick, dense, sampled) in enumerate(panels):
        yt = top + p * (ph + pg)
        Yv = lambda val, lo=lo, hi=hi, yt=yt: yt + ph - (val - lo) / (hi - lo) * ph
        cid = f'c{p}'
        o.append(f'<clipPath id="{cid}"><rect x="{PX0}" y="{yt}" width="{PX1 - PX0}" height="{ph}"/></clipPath>')
        # stance shading
        for s in range(2):
            xa, xb = PX(t0 + s * STEP), PX(t0 + s * STEP + TS)
            o.append(f'<rect x="{xa:.1f}" y="{yt}" width="{xb - xa:.1f}" height="{ph}" fill="#f2f2f2"/>')
        if lo < 0 < hi:
            o.append(line(PX0, Yv(0), PX1, Yv(0), '#ccc', 1))
        o.append(line(PX0, yt, PX0, yt + ph, G, 1.4))
        val = lo
        while val <= hi + 1e-9:
            o.append(line(PX0 - 5, Yv(val), PX0, Yv(val), G, 1.2))
            lab = f'{val:g}'
            o.append(txt(PX0 - 8, Yv(val) + 4, lab, 11, G, 'end'))
            val += tick
        o.append(txt(PX0 + 6, yt - 8, f'{name} ({unit_})', 12, G, 'start', 700))
        series = [(ser, sc, kind, idx, ts) for ser, sc, kind in sampled]
        for ser, sc, kind in dense:
            sub = didx[::8]
            pts = [(PX(t[i]), Yv(ser[i] * sc)) for i in sub]
            col, w, ex = style[kind]
            o.append(f'<g clip-path="url(#{cid})">' + poly(pts, 'none', col, w, False, ex) + '</g>')
        order = sorted(series, key=lambda s: 0 if s[2] == 'raw' else 1)
        for ser, sc, kind, ii, tt in order:
            pts = [(PX(tt[i]), Yv(ser[i] * sc)) for i in ii if ser[i] is not None]
            col, w, ex = style[kind]
            o.append(f'<g clip-path="url(#{cid})">' + poly(pts, 'none', col, w, False, ex) + '</g>')
    yb = top + 4 * (ph + pg) - pg
    o.append(line(PX0, yb, PX1, yb, G, 1.4))
    for i in range(0, 8):
        x = i * 0.1
        if x <= 2 * STEP + 1e-9:
            o.append(line(PX(t0 + x), yb, PX(t0 + x), yb + 5, G, 1.2))
            o.append(txt(PX(t0 + x), yb + 19, f'{x:.1f}', 11, G, 'middle'))
    o.append(txt((PX0 + PX1) / 2, yb + 38, 'time (s)', 12, G, 'middle', 700))
    # legend
    lx, ly = PX1 + 22, top + 14
    for k_, (lab, kind) in enumerate((('raw', 'raw'), ('filtered (6 Hz)', 'flt'), ('true', 'true'))):
        col, w, ex = style[kind]
        o.append(line(lx, ly + k_ * 22, lx + 26, ly + k_ * 22, col, max(w, 1.6), ex))
        o.append(txt(lx + 32, ly + k_ * 22 + 4, lab, 12, G))
    o.append(f'<rect x="{lx}" y="{ly + 58}" width="26" height="12" fill="#f2f2f2"/>')
    o.append(txt(lx + 32, ly + 68, 'stance', 12, G))
    # impact note on filtered acceleration
    yt = top + 3 * (ph + pg)
    o.append(txt(PX(t0 + STEP + 0.03) + 6, yt + 14, 'impact peak smoothed away', 11.5, ACCT, 'start'))
    write('fig-4.svg', 700, int(yb + 50), '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 5: marker set
def marker(x, y, r=5.5):
    return circ(x, y, r, G) + circ(x - r * 0.35, y - r * 0.35, r * 0.3, '#fff')


def jc(x, y):
    return (circ(x, y, 7, '#fff', ACC, 2) + line(x - 5, y, x + 5, y, ACC, 1.6) + line(x, y - 5, x, y + 5, ACC, 1.6))


def cluster(x, y, ang):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">',
         f'<rect x="-15" y="-19" width="30" height="38" rx="4" fill="#fff" stroke="{G}" stroke-width="1.4"/>']
    for dx, dy in ((-9, -12), (9, -12), (-9, 12), (9, 12)):
        o.append(marker(dx, dy, 4.2))
    o.append('</g>')
    return ''.join(o)


def fig5():
    o = []
    C = 300
    BODY = '#f1f1f1'
    # pelvis
    pel = [(C - 112, 70), (C - 70, 52), (C + 70, 52), (C + 112, 70), (C + 104, 140), (C + 76, 168),
           (C + 18, 180), (C - 18, 180), (C - 76, 168), (C - 104, 140)]
    hips = {s: (C + s * 58, 150) for s in (-1, 1)}
    knees = {s: (C + s * 62, 318) for s in (-1, 1)}
    ankles = {s: (C + s * 62, 478) for s in (-1, 1)}
    for s in (-1, 1):
        hx, hy = hips[s]
        kx, ky = knees[s]
        ax, ay = ankles[s]
        thigh = [(hx - s * 8 + s * 46, hy - 6), (kx + s * 22, ky - 4), (kx + s * 21, ky + 12),
                 (kx - s * 21, ky + 12), (kx - s * 22, ky - 4), (C + s * 6, 186)]
        o.append(poly(thigh, BODY, G, 1.6))
        shank = [(kx + s * 21, ky + 12), (ax + s * 13, ay - 6), (ax - s * 12, ay - 6), (kx - s * 21, ky + 12)]
        o.append(poly(shank, BODY, G, 1.6))
        foot = [(ax + s * 13, ay - 6), (ax + s * 22, ay + 26), (ax - s * 16, ay + 30), (ax - s * 12, ay - 6)]
        o.append(poly(foot, BODY, G, 1.6))
    o.append(poly(pel, BODY, G, 1.6))
    # long axes (dashed)
    for s in (-1, 1):
        o.append(line(*hips[s], *knees[s], LG, 1.3, ' stroke-dasharray="4 4"'))
        o.append(line(*knees[s], *ankles[s], LG, 1.3, ' stroke-dasharray="4 4"'))
    # markers
    for s in (-1, 1):
        kx, ky = knees[s]
        ax, ay = ankles[s]
        o.append(marker(C + s * 84, 72))                       # ASIS
        o.append(marker(kx + s * 24, ky + 2))                  # lateral epicondyle
        o.append(marker(kx - s * 24, ky + 2))                  # medial epicondyle
        o.append(marker(ax + s * 15, ay - 2))                  # lateral malleolus
        o.append(marker(ax - s * 14, ay - 2))                  # medial malleolus
        o.append(marker(ax + s * 18, ay + 22, 4.5))            # 5th metatarsal head
        o.append(marker(ax - s * 12, ay + 24, 4.5))            # 1st metatarsal head
        o.append(cluster(C + s * 92, 236, -s * 3))             # thigh cluster
        o.append(cluster(kx + s * 18, 400, 0))                 # shank cluster
    for s in (-1, 1):
        o.append(jc(*hips[s]))
        o.append(jc(*knees[s]))
        o.append(jc(*ankles[s]))
    # segment frames on the subject's left leg (viewer's right)
    def frame(x, y, up, lab):
        L = 46
        ux, uy = unit(*up)
        rx, ry = -uy, ux
        if rx < 0:
            rx, ry = -rx, -ry
        o.append(arrow(x, y, x + ux * L, y + uy * L, ACC, 2.4, 'aa'))
        o.append(arrow(x, y, x + rx * L, y + ry * L, ACC, 2.4, 'aa'))
        o.append(circ(x, y, 4.5, '#fff', ACC, 1.8) + circ(x, y, 1.6, ACC))
        o.append(txt(x + ux * L + 4, y + uy * L - 4, 'long axis', 11, ACCT, 'start'))
        o.append(txt(x + rx * L + 2, y + ry * L + 16, 'mediolateral', 11, ACCT, 'start'))
        o.append(txt(x + 10, y - 8, lab, 11.5, ACCT, 'start', 700))
    hx, hy = hips[1]
    kx, ky = knees[1]
    ax, ay = ankles[1]
    # draw frames slightly outside the body so they stay readable
    frame(500, 150, (hx - kx, hy - ky), 'thigh frame')
    frame(500, 360, (kx - ax, ky - ay), 'shank frame')
    o.append(txt(520, 190, '⊙ forward, out of page', 11, ACCT, 'start'))
    # labels on the left
    lab = [(72, 'anterior iliac spine'), (236, 'thigh cluster'), (320, 'femoral epicondyles'),
           (400, 'shank cluster'), (476, 'malleoli'), (504, 'metatarsal heads')]
    xs = {72: C - 84, 236: C - 92 - 16, 320: knees[-1][0] - 24, 400: knees[-1][0] - 18 - 16,
          476: ankles[-1][0] - 15, 504: ankles[-1][0] - 18}
    for y, s in lab:
        o.append(txt(24, y + 4, s, 12, G))
        o.append(line(24 + len(s) * 6.6 + 6, y, xs[y] - 8, y, LG, 1))
    # joint centre labels
    o.append(txt(C, 120, 'hip joint centres', 11.5, ACCT, 'middle', 700))
    # legend
    ly = 545
    o.append(marker(40, ly))
    o.append(txt(54, ly + 4, 'marker on the skin', 12, G))
    o.append(jc(210, ly))
    o.append(txt(226, ly + 4, 'joint centre (calculated)', 12, G))
    o.append(line(410, ly, 440, ly, LG, 1.3, ' stroke-dasharray="4 4"'))
    o.append(txt(448, ly + 4, 'segment long axis', 12, G))
    write('fig-5.svg', 700, 565, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 6: knee rotations
def fig6():
    o = []
    Z = unit(0.62, -0.42)            # mediolateral axis, drawn obliquely toward the viewer
    hip, knee, ankle = (300, 52), (360, 232), (262, 398)
    BODY = '#f1f1f1'

    def capsule(p, q, r0, r1):
        ux, uy = unit(q[0] - p[0], q[1] - p[1])
        nx, ny = -uy, ux
        return poly([(p[0] + nx * r0, p[1] + ny * r0), (q[0] + nx * r1, q[1] + ny * r1),
                     (q[0] - nx * r1, q[1] - ny * r1), (p[0] - nx * r0, p[1] - ny * r0)], BODY, G, 1.6)
    o.append(capsule(hip, knee, 34, 24))
    o.append(capsule(knee, ankle, 24, 14))
    o.append(circ(*knee, 23, BODY))
    # thigh long axis continued past the knee (dotted) and flexion angle arc
    tu = unit(knee[0] - hip[0], knee[1] - hip[1])
    su = unit(ankle[0] - knee[0], ankle[1] - knee[1])
    o.append(line(*hip, *knee, LG, 1.3, ' stroke-dasharray="4 4"'))
    o.append(line(*knee, knee[0] + tu[0] * 130, knee[1] + tu[1] * 130, LG, 1.3, ' stroke-dasharray="2 4"'))
    a0, a1 = math.atan2(tu[1], tu[0]), math.atan2(su[1], su[0])
    R = 62
    arc = [(knee[0] + R * math.cos(a0 + (a1 - a0) * i / 20), knee[1] + R * math.sin(a0 + (a1 - a0) * i / 20))
           for i in range(21)]
    o.append(poly(arc, 'none', G, 1.4, False))
    am = (a0 + a1) / 2
    o.append(txt(knee[0] + (R + 14) * math.cos(am), knee[1] + (R + 14) * math.sin(am) + 4, 'knee flexion angle',
                 11.5, G, 'start'))
    # 1: flexion axis = thigh mediolateral axis through the knee
    L = 150
    o.append(line(knee[0] - Z[0] * 70, knee[1] - Z[1] * 70, knee[0] + Z[0] * L, knee[1] + Z[1] * L, ACC, 2,
                  ' stroke-dasharray="7 4"'))
    ex, ey = knee[0] + Z[0] * (L - 8), knee[1] + Z[1] * (L - 8)
    rr = 20
    pts = [(ex + rr * math.cos(math.radians(d)), ey + rr * math.sin(math.radians(d))) for d in range(-200, 70, 10)]
    o.append(poly(pts, 'none', ACC, 2.4, False, ' marker-end="url(#aa)"'))
    o.append(txt(ex + 30, ey - 14, '1  flexion / extension', 12.5, ACCT, 'start', 700))
    o.append(txt(ex + 30, ey + 2, 'around the thigh’s', 11.5, G, 'start'))
    o.append(txt(ex + 30, ey + 17, 'mediolateral axis', 11.5, G, 'start'))
    # 2: floating axis, perpendicular to the ML axis and the shank long axis (in the sagittal plane)
    F = (-su[1], su[0])
    if F[0] < 0:
        F = (-F[0], -F[1])
    o.append(line(knee[0] - F[0] * 40, knee[1] - F[1] * 40, knee[0] + F[0] * 170, knee[1] + F[1] * 170, ACC, 2,
                  ' stroke-dasharray="7 4"'))
    fx, fy = knee[0] + F[0] * 160, knee[1] + F[1] * 160
    pts = []
    for d in range(-140, 160, 10):
        c, s_ = math.cos(math.radians(d)), math.sin(math.radians(d))
        pts.append((fx + 12 * c * su[0] + 22 * s_ * Z[0], fy + 12 * c * su[1] + 22 * s_ * Z[1]))
    o.append(poly(pts, 'none', ACC, 2.4, False, ' marker-end="url(#aa)"'))
    o.append(txt(fx + 24, fy - 4, '2  abduction / adduction', 12.5, ACCT, 'start', 700))
    o.append(txt(fx + 24, fy + 12, 'around the floating axis', 11.5, G, 'start'))
    # 3: rotation around the shank long axis
    o.append(line(*knee, ankle[0] + su[0] * 40, ankle[1] + su[1] * 40, ACC, 2, ' stroke-dasharray="7 4"'))
    mx, my = knee[0] + su[0] * 140, knee[1] + su[1] * 140
    pts = []
    for d in range(-60, 250, 10):
        c, s_ = math.cos(math.radians(d)), math.sin(math.radians(d))
        pts.append((mx + 30 * c * F[0] + 30 * s_ * Z[0] * 0.9, my + 30 * c * F[1] + 30 * s_ * Z[1] * 0.9))
    o.append(poly(pts, 'none', ACC, 2.4, False, ' marker-end="url(#aa)"'))
    o.append(txt(ankle[0] + 50, ankle[1] + 8, '3  internal / external rotation', 12.5, ACCT, 'start', 700))
    o.append(txt(ankle[0] + 50, ankle[1] + 24, 'around the shank’s long axis', 11.5, G, 'start'))
    o.append(circ(*knee, 4, ACC))
    o.append(txt(hip[0] - 46, hip[1] + 40, 'thigh', 13, G, 'end', 700))
    o.append(txt(ankle[0] - 40, ankle[1] - 60, 'shank', 13, G, 'end', 700))
    write('fig-6.svg', 700, 450, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 7: inverse kinematics
def fig7():
    o = []
    BODY = '#f1f1f1'
    pel = (300, 80)
    hip = (318, 118)
    knee = (352, 262)
    ankle = (292, 402)
    toe = (372, 430)
    heel = (270, 418)

    def capsule(p, q, r0, r1):
        ux, uy = unit(q[0] - p[0], q[1] - p[1])
        nx, ny = -uy, ux
        return poly([(p[0] + nx * r0, p[1] + ny * r0), (q[0] + nx * r1, q[1] + ny * r1),
                     (q[0] - nx * r1, q[1] - ny * r1), (p[0] - nx * r0, p[1] - ny * r0)], BODY, '#ccc', 1.2)
    o.append(capsule(hip, knee, 34, 22))
    o.append(capsule(knee, ankle, 22, 12))
    o.append(poly([heel, (ankle[0] - 6, ankle[1] - 12), (ankle[0] + 16, ankle[1] - 6), toe, (toe[0] - 4, toe[1] + 8),
                   (heel[0] + 2, heel[1] + 10)], BODY, '#ccc', 1.2))
    o.append(f'<ellipse cx="{pel[0] + 10}" cy="{pel[1] + 14}" rx="64" ry="40" fill="{BODY}" stroke="#ccc" stroke-width="1.2"/>')
    # skeleton
    o.append(poly([(pel[0] - 40, pel[1] + 10), (pel[0] + 50, pel[1] + 10), hip, (pel[0] - 40, pel[1] + 10)],
                  'none', G, 2.4, False))
    o.append(poly([hip, knee, ankle, toe], 'none', G, 3, False))
    o.append(line(ankle[0], ankle[1], heel[0], heel[1], G, 3))
    o.append(line(heel[0], heel[1], toe[0], toe[1], G, 3))
    for p in (hip, knee, ankle):
        o.append(circ(*p, 6, '#fff', G, 2))
    # model markers (on the segments) and measured markers (slightly off)
    def along(p, q, f, off):
        ux, uy = unit(q[0] - p[0], q[1] - p[1])
        return (p[0] + (q[0] - p[0]) * f - uy * off, p[1] + (q[1] - p[1]) * f + ux * off)
    model = [(pel[0] + 56, pel[1] + 2), (pel[0] - 46, pel[1] - 2),
             along(hip, knee, 0.45, -30), along(hip, knee, 0.62, -28), along(hip, knee, 1.0, -22),
             along(knee, ankle, 0.4, -20), along(knee, ankle, 0.6, -17), along(knee, ankle, 1.0, -12),
             (heel[0] - 6, heel[1] + 2), (toe[0] - 6, toe[1] - 6)]
    random.seed(3)
    errs = [(6, -4), (-5, 5), (7, 3), (-4, 8), (5, -6), (-7, -2), (4, 6), (-5, 4), (3, -6), (6, 4)]
    errs[2] = (14, 6)
    for (mx, my), (dx, dy) in zip(model, errs):
        o.append(line(mx, my, mx + dx, my + dy, ACC, 2))
        o.append(marker(mx + dx, my + dy, 5))
        o.append(circ(mx, my, 6, '#fff', ACC, 2))
    # labels
    o.append(txt(410, 70, 'pelvis: 6 degrees of freedom', 12, G))
    o.append(txt(410, 120, 'hip: 3 rotations', 12, G))
    o.append(line(404, 116, hip[0] + 10, hip[1], LG, 1))
    o.append(txt(410, 262, 'knee: hinge', 12, G))
    o.append(line(404, 258, knee[0] + 10, knee[1], LG, 1))
    o.append(txt(410, 402, 'ankle', 12, G))
    o.append(line(404, 398, ankle[0] + 12, ankle[1], LG, 1))
    mx, my = model[2]
    o.append(txt(mx + 30, my + 2, 'larger error: misplaced', 11.5, ACCT, 'start', 700))
    o.append(txt(mx + 30, my + 18, 'marker or soft tissue', 11.5, ACCT, 'start'))
    # legend
    ly = 478
    o.append(marker(60, ly, 5))
    o.append(txt(74, ly + 4, 'measured marker', 12, G))
    o.append(circ(230, ly, 6, '#fff', ACC, 2))
    o.append(txt(244, ly + 4, 'model marker', 12, G))
    o.append(line(370, ly, 396, ly, ACC, 2))
    o.append(txt(404, ly + 4, 'remaining error (minimised)', 12, G))
    write('fig-7.svg', 700, 498, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 8: joint angles
TO = 38
JOINTS = [
    ('hip', 'flexion (+) / extension (−)', -20, 60, 20,
     [(0, 30), (20, 14), (38, -10), (46, -8), (62, 16), (80, 40), (90, 38)]),
    ('knee', 'flexion', 0, 120, 30,
     [(0, 16), (12, 42), (26, 30), (38, 18), (52, 58), (69, 108), (78, 98), (88, 50), (95, 14)]),
    ('ankle', 'dorsiflexion (+) / plantarflexion (−)', -30, 30, 15,
     [(0, 2), (17, 20), (30, 9), (38, -20), (46, -16), (62, -2), (76, 6), (90, 4)]),
]


def periodic_curve(keys, n=200, sd=2.5):
    k = sorted(keys)
    m = len(k)
    pts = []
    for i in range(n):
        x = 100 * i / n
        j = max(idx for idx in range(m) if k[idx][0] <= x)
        p0, p1, p2, p3 = (k[(j - 1) % m], k[j], k[(j + 1) % m], k[(j + 2) % m])
        x1 = p1[0]
        x2 = p2[0] + (100 if j + 1 >= m else 0)
        u = (x - x1) / (x2 - x1)
        y0, y1, y2, y3 = p0[1], p1[1], p2[1], p3[1]
        y = 0.5 * ((2 * y1) + (-y0 + y2) * u + (2 * y0 - 5 * y1 + 4 * y2 - y3) * u * u
                   + (-y0 + 3 * y1 - 3 * y2 + y3) * u ** 3)
        pts.append(y)
    # circular Gaussian smoothing
    w = [math.exp(-0.5 * ((d * 100 / n) / sd) ** 2) for d in range(-n // 2, n // 2)]
    out = []
    for i in range(n):
        s = sum(w[d] * pts[(i + d - n // 2) % n] for d in range(n))
        out.append(s / sum(w))
    out.append(out[0])
    return out


def fig8():
    o = []
    PX0, PX1 = 110, 600
    PX = lambda p: PX0 + p / 100 * (PX1 - PX0)
    ph, pg, top = 120, 40, 40
    for j, (name, desc, lo, hi, tick, keys) in enumerate(JOINTS):
        yt = top + j * (ph + pg)
        Yv = lambda v, lo=lo, hi=hi, yt=yt: yt + ph - (v - lo) / (hi - lo) * ph
        o.append(f'<rect x="{PX(0):.1f}" y="{yt}" width="{PX(TO) - PX(0):.1f}" height="{ph}" fill="#f2f2f2"/>')
        if lo < 0 < hi:
            o.append(line(PX0, Yv(0), PX1, Yv(0), '#ccc', 1))
        o.append(line(PX0, yt, PX0, yt + ph, G, 1.4))
        v = lo
        while v <= hi + 1e-9:
            o.append(line(PX0 - 5, Yv(v), PX0, Yv(v), G, 1.2))
            o.append(txt(PX0 - 8, Yv(v) + 4, f'{v:g}'.replace('-', '−'), 11, G, 'end'))
            v += tick
        o.append(txt(PX0 + 6, yt - 8, name, 13, ACCT, 'start', 700))
        o.append(txt(PX0 + 6 + len(name) * 8.5 + 8, yt - 8, f'{desc} (°)', 11.5, G, 'start'))
        ys = periodic_curve(keys)
        n = len(ys) - 1
        pts = [(PX(100 * i / n), Yv(y)) for i, y in enumerate(ys)]
        o.append(poly(pts, 'none', ACC, 2.6, False))
    yb = top + 3 * (ph + pg) - pg
    o.append(line(PX0, yb, PX1, yb, G, 1.4))
    for p in range(0, 101, 20):
        o.append(line(PX(p), yb, PX(p), yb + 5, G, 1.2))
        o.append(txt(PX(p), yb + 19, str(p), 11, G, 'middle'))
    o.append(txt((PX0 + PX1) / 2 + 60, yb + 46, 'stride (%)', 12, G, 'middle', 700))
    o.append(txt(PX(TO / 2), top + 16, 'stance', 12, G, 'middle', 700))
    o.append(txt((PX(TO) + PX(100)) / 2, top + 16, 'swing', 12, G, 'middle', 700))
    o.append(txt(PX(0), yb + 19 + 15, 'touchdown', 10.5, G, 'middle'))
    o.append(txt(PX(TO), yb + 19 + 15, 'toe-off', 10.5, G, 'middle'))
    o.append(line(PX(TO), yb, PX(TO), yb + 22, G, 1, ' stroke-dasharray="2 2"'))
    write('fig-8.svg', 700, int(yb + 58), '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
    fig7()
    fig8()
