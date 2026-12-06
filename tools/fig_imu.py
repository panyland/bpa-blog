"""Figures for the Part 9 post 'Inertial sensors and wearables'. Drawing helpers come from fig_motion.py.
Run from the repo root: python3 tools/fig_imu.py
  -> fig-1.svg  Sensing principles (accelerometer, gyroscope, magnetometer) and accelerometer readings at rest,
                in free fall and during a push-off
  -> fig-2.svg  Simulated tilt over 60 s at 100 Hz. True angle 25 sin(2 pi t/17) + 12 sin(2 pi t/6.1 + 1) deg.
                Gyro = true rate + 0.4 deg/s bias + N(0, 1 deg/s). Accelerometer tilt = true + N(0, 2 deg), plus
                15 sin(2 pi 2.8 t) + N(0, 6 deg) during running (20-40 s). Two-state Kalman filter (angle, bias).
  -> fig-3.svg  Kalman filter predict-update loop and the fusion of two Gaussians
  -> fig-4.svg  Foot-mounted IMU, 5 s of running: stride 0.72 s, stance 0.25 s, swing velocity 10 sin^2(pi u) m/s
                (stride length 2.35 m, about 3.3 m/s). Measured forward acceleration = true + 0.25 m/s2 (about 1.5 deg tilt
                error) + N(0, 0.3 m/s2) at 200 Hz. With zero-velocity updates: v = 0 in stance and the velocity
                drift over each swing removed linearly.
  -> fig-5.svg  Thigh and shank IMUs: sensor vs anatomical axes, joint centre vectors r1, r2 and knee axis j
  -> fig-6.svg  Schematic shank mediolateral angular velocity over two running strides with gait events"""

import math
import random
from fig_motion import txt, line, circ, poly, defs, arrow, unit, G, LG, FONT

DIR = 'posts/inertial-sensors-and-wearables/'
ACC = '#5d7189'
ACCL = '#dfe5ec'
ACCT = '#4d5f75'
BODY = '#f1f1f1'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{defs()}{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def gauss(x, mu, sd):
    return math.exp(-0.5 * ((x - mu) / sd) ** 2)


def axes_panel(o, x0, x1, yt, h, lo, hi, tick, fmt='{:g}', label=None):
    Y = lambda v: yt + h - (v - lo) / (hi - lo) * h
    if lo < 0 < hi:
        o.append(line(x0, Y(0), x1, Y(0), '#ccc', 1))
    o.append(line(x0, yt, x0, yt + h, G, 1.4))
    v = lo
    while v <= hi + 1e-9:
        o.append(line(x0 - 5, Y(v), x0, Y(v), G, 1.2))
        o.append(txt(x0 - 8, Y(v) + 4, fmt.format(v).replace('-', '−'), 11, G, 'end'))
        v += tick
    if label:
        o.append(txt(x0 + 6, yt - 8, label, 12, G, 'start', 700))
    return Y


def time_axis(o, X, x0, x1, yb, ticks, label, fmt='{:g}'):
    o.append(line(x0, yb, x1, yb, G, 1.4))
    for t in ticks:
        o.append(line(X(t), yb, X(t), yb + 5, G, 1.2))
        o.append(txt(X(t), yb + 19, fmt.format(t), 11, G, 'middle'))
    o.append(txt((x0 + x1) / 2, yb + 38, label, 12, G, 'middle', 700))


def spring(x1, y, x2, n=6, amp=7):
    pts = [(x1, y)]
    L = x2 - x1
    for i in range(1, 2 * n):
        pts.append((x1 + L * (i / (2 * n)), y + (amp if i % 2 else -amp)))
    pts.append((x2, y))
    return poly(pts, 'none', G, 1.6, False)


def imu_box(cx, cy, ang, w=40, h=26):
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({ang:.1f})">'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{ACCL}" stroke="{ACC}" stroke-width="1.8"/>'
            f'</g>')


# ---------------------------------------------------------------- fig 1: sensors
def fig1():
    o = []
    # accelerometer
    cx, cy = 120, 110
    o.append(f'<rect x="{cx - 90}" y="{cy - 55}" width="180" height="110" rx="6" fill="#fafafa" stroke="{G}" stroke-width="1.8"/>')
    dx = -10   # mass lags behind (frame accelerates to the right)
    o.append(spring(cx - 90, cy, cx - 28 + dx))
    o.append(spring(cx + 28 + dx, cy, cx + 90))
    o.append(f'<rect x="{cx - 28 + dx}" y="{cy - 22}" width="56" height="44" rx="4" fill="{ACCL}" stroke="{ACC}" stroke-width="1.8"/>')
    o.append(txt(cx + dx, cy + 4, 'mass', 11.5, ACCT, 'middle', 700))
    for sx in (-1, 1):
        o.append(line(cx - 22, cy + sx * 34, cx + 22, cy + sx * 34, G, 3))
    o.append(txt(cx + 30, cy - 38, 'electrodes', 10.5, G, 'start'))
    o.append(arrow(cx - 30, cy + 76, cx + 30, cy + 76, G, 2))
    o.append(txt(cx, cy + 96, 'frame accelerates, mass lags', 11.5, G, 'middle'))
    o.append(txt(cx, 34, 'accelerometer', 14, G, 'middle', 700))
    # gyroscope
    cx = 350
    o.append(f'<rect x="{cx - 90}" y="{cy - 55}" width="180" height="110" rx="6" fill="#fafafa" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<rect x="{cx - 26}" y="{cy - 20}" width="52" height="40" rx="4" fill="{ACCL}" stroke="{ACC}" stroke-width="1.8"/>')
    o.append(arrow(cx - 4, cy + 32, cx - 50, cy + 32, G, 1.8))
    o.append(arrow(cx + 4, cy + 32, cx + 50, cy + 32, G, 1.8))
    o.append(txt(cx, cy + 48, 'drive vibration', 10.5, G, 'middle'))
    o.append(arrow(cx + 40, cy + 6, cx + 40, cy - 40, ACC, 2.6, 'aa'))
    o.append(txt(cx + 46, cy - 26, 'Coriolis', 10.5, ACCT, 'start', 700))
    o.append(txt(cx + 46, cy - 13, 'force', 10.5, ACCT, 'start', 700))
    o.append(circ(cx - 60, cy - 30, 8, '#fff', G, 1.6) + circ(cx - 60, cy - 30, 2, G))
    pts = [(cx - 60 + 18 * math.cos(math.radians(a)), cy - 30 + 18 * math.sin(math.radians(a))) for a in range(200, 470, 15)]
    o.append(poly(pts, 'none', G, 1.6, False, ' marker-end="url(#ag)"'))
    o.append(txt(cx - 60, cy + 4, 'rotation ω', 10.5, G, 'middle'))
    o.append(txt(cx, cy + 96, 'rotation pushes the mass sideways', 11.5, G, 'middle'))
    o.append(txt(cx, 34, 'gyroscope', 14, G, 'middle', 700))
    # magnetometer
    cx = 580
    o.append(circ(cx, cy, 52, '#fafafa', G, 1.8))
    o.append(arrow(cx, cy, cx + 26, cy - 44, ACC, 3, 'aa'))
    o.append(txt(cx + 30, cy - 46, 'north', 11, ACCT, 'start', 700))
    o.append(arrow(cx, cy, cx + 48, cy, G, 1.8))
    o.append(txt(cx + 34, cy + 16, 'sensor x', 10.5, G, 'start'))
    a0, a1 = 0, -59
    pts = [(cx + 30 * math.cos(math.radians(a)), cy + 30 * math.sin(math.radians(a))) for a in range(a0, a1 - 1, -5)]
    o.append(poly(pts, 'none', G, 1.3, False))
    o.append(txt(cx + 34, cy - 14, 'ψ', 13, G, 'start', 700, italic=True))
    o.append(txt(cx, cy + 96, 'Earth’s field gives the heading ψ', 11.5, G, 'middle'))
    o.append(txt(cx, 34, 'magnetometer', 14, G, 'middle', 700))
    # bottom row: what the accelerometer reads
    yb = 300
    o.append(line(20, yb - 50, 680, yb - 50, '#e4e4e4', 1))
    o.append(txt(20, yb - 26, 'what the accelerometer reads (specific force f = a − g)', 12.5, G, 'start', 700))
    scenes = [(120, 'at rest', 'a = 0', 'f = 1 g up', 1.0, True),
              (350, 'free fall', 'a = 1 g down', 'f = 0', 0.0, False),
              (580, 'push-off', 'a = 1.5 g up', 'f = 2.5 g up', 2.5, True)]
    for cx, name, a, f, mag, table in scenes:
        by = yb + 100
        o.append(imu_box(cx, by, 0, 44, 28))
        if table:
            o.append(line(cx - 60, by + 15, cx + 60, by + 15, G, 2.4))
            for k in range(7):
                o.append(line(cx - 56 + k * 18, by + 15, cx - 64 + k * 18, by + 25, G, 1.2))
        else:
            for k in (-1, 1):
                o.append(line(cx + 34 * k, by - 18, cx + 34 * k, by + 18, LG, 1.2, ' stroke-dasharray="3 3"'))
        if mag > 0:
            o.append(arrow(cx, by - 16, cx, by - 16 - 28 * mag, ACC, 3.2, 'aa'))
        else:
            o.append(circ(cx, by - 30, 4, ACC))
        o.append(txt(cx, yb + 6 + 0, name, 13, G, 'middle', 700))
        o.append(txt(cx + 34, by - 40, f, 12, ACCT, 'start', 700))
        o.append(txt(cx, by + 46, a, 11.5, G, 'middle'))
    write('fig-1.svg', 700, yb + 160, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 2: tilt estimation
def tilt_sim():
    random.seed(11)
    dt = 0.01
    N = 6000
    th = lambda t: 25 * math.sin(2 * math.pi * t / 17) + 12 * math.sin(2 * math.pi * t / 6.1 + 1)
    om = lambda t: (25 * 2 * math.pi / 17 * math.cos(2 * math.pi * t / 17)
                    + 12 * 2 * math.pi / 6.1 * math.cos(2 * math.pi * t / 6.1 + 1))
    t = [i * dt for i in range(N)]
    true = [th(x) for x in t]
    gyro = [om(x) + 0.4 + random.gauss(0, 1.0) for x in t]
    accm = []
    for x in t:
        e = random.gauss(0, 2)
        if 20 <= x < 40:
            e += 15 * math.sin(2 * math.pi * 2.8 * x) + random.gauss(0, 6)
        accm.append(th(x) + e)
    gint = [true[0]]
    for k in range(1, N):
        gint.append(gint[-1] + gyro[k] * dt)
    # two-state Kalman filter: angle and gyro bias
    x0, x1 = accm[0], 0.0
    P = [[25.0, 0.0], [0.0, 1.0]]
    qa, qb, R = (1.0 * dt) ** 2, 1e-7, 15.0 ** 2
    kf = [x0]
    for k in range(1, N):
        x0 = x0 + (gyro[k] - x1) * dt
        p00 = P[0][0] - dt * (P[1][0] + P[0][1]) + dt * dt * P[1][1] + qa
        p01 = P[0][1] - dt * P[1][1]
        p10 = P[1][0] - dt * P[1][1]
        p11 = P[1][1] + qb
        S = p00 + R
        k0, k1 = p00 / S, p10 / S
        y = accm[k] - x0
        x0 += k0 * y
        x1 += k1 * y
        P = [[(1 - k0) * p00, (1 - k0) * p01], [p10 - k1 * p00, p11 - k1 * p01]]
        kf.append(x0)
    return t, true, gint, accm, kf, x1


def fig2():
    t, true, gint, accm, kf, bias = tilt_sim()
    rms = math.sqrt(sum((a - b) ** 2 for a, b in zip(kf, true)) / len(t))
    print(f'  KF rms error {rms:.2f} deg, final bias estimate {bias:.2f} deg/s')
    o = []
    X0, X1 = 90, 560
    X = lambda x: X0 + x / 60 * (X1 - X0)
    panels = [('gyroscope and accelerometer alone', [(accm, LG, 1.0, '', 3), (gint, G, 2.0, '', 10)]),
              ('Kalman filter', [(kf, ACC, 2.4, '', 10)])]
    ph, top, pg = 170, 40, 60
    for p, (title, series) in enumerate(panels):
        yt = top + p * (ph + pg)
        o.append(f'<rect x="{X(20):.1f}" y="{yt}" width="{X(40) - X(20):.1f}" height="{ph}" fill="#f4f4f4"/>')
        Y = axes_panel(o, X0, X1, yt, ph, -60, 60, 30, label=f'tilt angle (°): {title}')
        cid = f'k{p}'
        o.append(f'<clipPath id="{cid}"><rect x="{X0}" y="{yt}" width="{X1 - X0}" height="{ph}"/></clipPath>')
        for ser, col, w, ex, step in series:
            pts = [(X(t[i]), Y(ser[i])) for i in range(0, len(t), step)]
            o.append(f'<g clip-path="url(#{cid})">' + poly(pts, 'none', col, w, False, ex) + '</g>')
        pts = [(X(t[i]), Y(true[i])) for i in range(0, len(t), 10)]
        o.append(poly(pts, 'none', G, 1.3, False, ' stroke-dasharray="4 3"'))
        o.append(txt(X(30), yt + 14, 'running', 11, G, 'middle', 700))
    yb = top + 2 * ph + pg
    time_axis(o, X, X0, X1, yb, range(0, 61, 10), 'time (s)')
    lx, ly = X1 + 18, top + 20
    for k, (lab, col, w, ex) in enumerate((('true', G, 1.3, ' stroke-dasharray="4 3"'), ('gyroscope', G, 2.0, ''),
                                           ('accelerometer', LG, 1.6, ''), ('Kalman filter', ACC, 2.4, ''))):
        o.append(line(lx, ly + k * 22, lx + 24, ly + k * 22, col, w, ex))
        o.append(txt(lx + 30, ly + k * 22 + 4, lab, 12, G))
    Yt = lambda v: top + ph - (v + 60) / 120 * ph
    o.append(txt(X(58), Yt(gint[5600]) - 10, 'drift', 11.5, G, 'end', 700))
    write('fig-2.svg', 700, yb + 50, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 3: Kalman loop
def fig3():
    o = []
    bw, bh = 200, 78
    px, py = 100, 50
    ux, uy = 100, 230
    for x, y, t1, t2, t3 in ((px, py, 'Predict', 'integrate the gyroscope', 'uncertainty grows'),
                             (ux, uy, 'Update', 'compare with accelerometer', 'and magnetometer; shrinks')):
        o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="#fff" stroke="{ACC}" stroke-width="1.8"/>')
        o.append(txt(x + bw / 2, y + 26, t1, 14, ACCT, 'middle', 700))
        o.append(txt(x + bw / 2, y + 46, t2, 11.5, G, 'middle'))
        o.append(txt(x + bw / 2, y + 62, t3, 11.5, G, 'middle'))
    # loop arrows
    o.append(poly([(px + bw, py + bh / 2), (px + bw + 40, py + bh / 2), (px + bw + 40, uy + bh / 2 - 0)], 'none', G, 1.8, False))
    o.append(arrow(px + bw + 40, uy + bh / 2, ux + bw + 4, uy + bh / 2, G, 1.8))
    o.append(poly([(ux, uy + bh / 2), (ux - 24, uy + bh / 2), (ux - 24, py + bh / 2)], 'none', G, 1.8, False))
    o.append(arrow(ux - 24, py + bh / 2, px - 4, py + bh / 2, G, 1.8))
    o.append(txt(px + bw + 48, (py + uy + bh) / 2 - 4, 'prediction', 11, G))
    o.append(txt(px + bw + 48, (py + uy + bh) / 2 + 10, 'θ⁻, P⁻', 11, G, italic=True))
    o.append(txt(ux - 30, (py + uy + bh) / 2 - 4, 'estimate', 11, G, 'end'))
    o.append(txt(ux - 30, (py + uy + bh) / 2 + 10, 'θ, P', 11, G, 'end', italic=True))
    o.append(arrow(px + bw / 2, 16, px + bw / 2, py - 4, G, 1.6))
    o.append(txt(px + bw / 2 + 8, 26, 'gyroscope ω', 11, G))
    o.append(arrow(ux + bw / 2, uy + bh + 34, ux + bw / 2, uy + bh + 4, G, 1.6))
    o.append(txt(ux + bw / 2 + 8, uy + bh + 30, 'accelerometer, magnetometer', 11, G))
    # Gaussians on the right
    X0, X1, Yb = 420, 690, 260
    X = lambda v: X0 + (v + 20) / 60 * (X1 - X0)
    mp, sp = 0.0, 7.0
    mm, sm = 18.0, 5.0
    K = sp ** 2 / (sp ** 2 + sm ** 2)
    mf, sf = mp + K * (mm - mp), math.sqrt((1 - K) * sp ** 2)
    scale = 150 * sf
    curves = [(mp, sp, G, 1.8, ' stroke-dasharray="5 4"', 'prediction'),
              (mm, sm, LG, 2.0, '', 'measurement'),
              (mf, sf, ACC, 2.6, '', 'combined')]
    for m, s, col, w, ex, lab in curves:
        pts = []
        for i in range(201):
            v = -20 + 60 * i / 200
            pts.append((X(v), Yb - scale / (s) * gauss(v, m, s)))
        o.append(poly(pts, 'none', col, w, False, ex))
        dx = {'prediction': 0, 'measurement': 34, 'combined': -10}[lab]
        o.append(txt(X(m) + dx, Yb - scale / s - 10, lab, 12, ACCT if col == ACC else G, 'middle', 700))
    o.append(line(X0, Yb, X1, Yb, G, 1.4))
    o.append(txt((X0 + X1) / 2, Yb + 22, 'angle', 12, G, 'middle'))
    o.append(txt(X(mf), Yb + 40, f'K = P⁻ / (P⁻ + R) ≈ {K:.2f}', 12, ACCT, 'middle', italic=True))
    write('fig-3.svg', 700, 360, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 4: ZUPT
def zupt_sim():
    random.seed(5)
    dt = 1 / 200
    T, TS = 0.72, 0.25
    TW = T - TS
    VP = 10.0
    N = int(5.0 / dt) + 1
    t = [i * dt for i in range(N)]

    def vt(x):
        s = x % T
        return 0.0 if s < TS else VP * math.sin(math.pi * (s - TS) / TW) ** 2

    def at(x):
        s = x % T
        return 0.0 if s < TS else VP * math.pi / TW * math.sin(2 * math.pi * (s - TS) / TW)
    vtrue = [vt(x) for x in t]
    meas = [at(x) + 0.25 + random.gauss(0, 0.3) for x in t]
    vfree = [0.0]
    for k in range(1, N):
        vfree.append(vfree[-1] + 0.5 * (meas[k] + meas[k - 1]) * dt)
    # zero-velocity updates
    vz = [0.0] * N
    stance = [(x % T) < TS for x in t]
    k = 0
    while k < N:
        if stance[k]:
            vz[k] = 0.0
            k += 1
            continue
        j = k
        v = 0.0
        seg = []
        while j < N and not stance[j]:
            v += 0.5 * (meas[j] + meas[j - 1]) * dt
            seg.append(v)
            j += 1
        if j < N:
            e = seg[-1]
            n = len(seg)
            seg = [s - e * (i + 1) / n for i, s in enumerate(seg)]
        vz[k:j] = seg
        k = j
    def integ(v):
        p = [0.0]
        for i in range(1, N):
            p.append(p[-1] + 0.5 * (v[i] + v[i - 1]) * dt)
        return p
    ptrue, pfree, pz = integ(vtrue), integ(vfree), integ(vz)
    return t, vtrue, vfree, vz, [a - b for a, b in zip(pfree, ptrue)], [a - b for a, b in zip(pz, ptrue)], stance


def fig4():
    t, vtrue, vfree, vz, efree, ez, stance = zupt_sim()
    print(f'  final position error: free {efree[-1]:.2f} m, ZUPT {ez[-1] * 100:.1f} cm')
    o = []
    X0, X1 = 90, 560
    X = lambda x: X0 + x / 5 * (X1 - X0)
    ph, top, pg = 170, 40, 60

    def shade(yt):
        k = 0
        while k < len(t):
            if stance[k]:
                j = k
                while j < len(t) and stance[j]:
                    j += 1
                o.append(f'<rect x="{X(t[k]):.1f}" y="{yt}" width="{X(t[j - 1]) - X(t[k]):.1f}" height="{ph}" fill="#f2f2f2"/>')
                k = j
            else:
                k += 1
    shade(top)
    Y = axes_panel(o, X0, X1, top, ph, -2, 12, 2, label='forward velocity of the foot (m/s)')
    o.append(poly([(X(t[i]), Y(vfree[i])) for i in range(0, len(t), 2)], 'none', LG, 2.0, False))
    o.append(poly([(X(t[i]), Y(vz[i])) for i in range(0, len(t), 2)], 'none', ACC, 2.4, False))
    o.append(poly([(X(t[i]), Y(vtrue[i])) for i in range(0, len(t), 2)], 'none', G, 1.3, False, ' stroke-dasharray="4 3"'))
    yt = top + ph + pg
    shade(yt)
    Y2 = axes_panel(o, X0, X1, yt, ph, -1, 4, 1, label='position error (m)')
    o.append(poly([(X(t[i]), Y2(efree[i])) for i in range(0, len(t), 2)], 'none', LG, 2.0, False))
    o.append(poly([(X(t[i]), Y2(ez[i])) for i in range(0, len(t), 2)], 'none', ACC, 2.4, False))
    o.append(txt(X(4.9), Y2(efree[-1]) - 8, 'without', 11.5, G, 'end', 700))
    o.append(txt(X(4.9), Y2(0) - 8, 'with zero-velocity updates', 11.5, ACCT, 'end', 700))
    yb = yt + ph
    time_axis(o, X, X0, X1, yb, range(0, 6), 'time (s)')
    lx, ly = X1 + 18, top + 20
    for k, (lab, col, w, ex) in enumerate((('true', G, 1.3, ' stroke-dasharray="4 3"'),
                                           ('integrated', LG, 2.0, ''), ('with zero-', ACC, 2.4, ''))):
        o.append(line(lx, ly + k * 22, lx + 24, ly + k * 22, col, w, ex))
        o.append(txt(lx + 30, ly + k * 22 + 4, lab, 12, G))
    o.append(txt(lx + 30, ly + 2 * 22 + 19, 'velocity updates', 12, G))
    o.append(f'<rect x="{lx}" y="{ly + 82}" width="24" height="12" fill="#f2f2f2"/>')
    o.append(txt(lx + 30, ly + 92, 'stance', 12, G))
    write('fig-4.svg', 700, yb + 50, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 5: sensors on thigh and shank
def capsule(p, q, r0, r1):
    ux, uy = unit(q[0] - p[0], q[1] - p[1])
    nx, ny = -uy, ux
    return poly([(p[0] + nx * r0, p[1] + ny * r0), (q[0] + nx * r1, q[1] + ny * r1),
                 (q[0] - nx * r1, q[1] - ny * r1), (p[0] - nx * r0, p[1] - ny * r0)], BODY, G, 1.6)


def fig5():
    o = []
    hip, knee, ankle = (260, 40), (320, 236), (238, 420)
    o.append(capsule(hip, knee, 40, 26))
    o.append(capsule(knee, ankle, 26, 15))
    o.append(circ(*knee, 25, BODY))
    o.append(line(*hip, *knee, LG, 1.2, ' stroke-dasharray="4 4"'))
    o.append(line(*knee, *ankle, LG, 1.2, ' stroke-dasharray="4 4"'))

    def sensor(p, q, f, off, extra_rot, name, la='end'):
        su = unit(q[0] - p[0], q[1] - p[1])
        n = (-su[1], su[0])
        c = (p[0] + (q[0] - p[0]) * f + n[0] * off, p[1] + (q[1] - p[1]) * f + n[1] * off)
        seg_ang = math.degrees(math.atan2(su[1], su[0]))
        ang = seg_ang + 90 + extra_rot
        # strap
        o.append(line(c[0] - n[0] * 30, c[1] - n[1] * 30, c[0] + n[0] * 30, c[1] + n[1] * 30, '#999', 7,
                      ' stroke-opacity="0.45"'))
        o.append(imu_box(*c, ang))
        # sensor axes (grey)
        a = math.radians(ang)
        ex, ey = math.cos(a), math.sin(a)
        o.append(arrow(c[0], c[1], c[0] + ex * 50, c[1] + ey * 50, G, 1.6))
        o.append(arrow(c[0], c[1], c[0] + ey * 50, c[1] - ex * 50, G, 1.6))
        o.append(txt(c[0] + ex * 58, c[1] + ey * 58 + 4, 'x', 11, G, 'middle', 700, italic=True))
        o.append(txt(c[0] + ey * 58, c[1] - ex * 58 + 4, 'y', 11, G, 'middle', 700, italic=True))
        # anatomical axes (accent): long axis up the segment, forward axis
        up = (-su[0], -su[1])
        fw = (up[1] * -1, up[0]) if up[1] * -1 > 0 else (up[1], -up[0])
        o.append(arrow(c[0], c[1], c[0] + up[0] * 66, c[1] + up[1] * 66, ACC, 2.2, 'aa'))
        o.append(arrow(c[0], c[1], c[0] + fw[0] * 66, c[1] + fw[1] * 66, ACC, 2.2, 'aa'))
        o.append(txt(c[0] + up[0] * 66 + (-8 if la == 'end' else 10), c[1] + up[1] * 66 + 4, 'long axis', 11, ACCT, la, 700))
        o.append(txt(c[0] + fw[0] * 74, c[1] + fw[1] * 74 + 14, 'forward', 11, ACCT, 'start', 700))
        o.append(txt(c[0] - 78, c[1] + 4, name, 12.5, G, 'end', 700))
        return c
    c1 = sensor(hip, knee, 0.45, 0, 28, 'thigh IMU')
    c2 = sensor(knee, ankle, 0.48, 0, -22, 'shank IMU', 'start')
    # joint centre vectors
    for c, lab in ((c1, 'r₁'), (c2, 'r₂')):
        o.append(arrow(c[0], c[1], knee[0] - (knee[0] - c[0]) * 0.1, knee[1] - (knee[1] - c[1]) * 0.1, ACC, 2,
                       'aa', ' stroke-dasharray="6 4"'))
        mx, my = (c[0] + knee[0]) / 2, (c[1] + knee[1]) / 2
        o.append(txt(mx + 12, my + 4, lab, 14, ACCT, 'start', 700, italic=True))
    o.append(circ(*knee, 8, '#fff', ACC, 2) + circ(*knee, 2.6, ACC))
    o.append(txt(knee[0] - 16, knee[1] + 4, 'j', 14, ACCT, 'end', 700, italic=True))
    o.append(txt(430, 236, 'knee joint centre;', 12, G))
    o.append(txt(430, 252, 'hinge axis j out of the page', 12, G))
    o.append(line(424, 240, knee[0] + 12, knee[1], LG, 1))
    # legend
    ly = 455
    o.append(line(40, ly, 70, ly, G, 1.6))
    o.append(txt(78, ly + 4, 'sensor axes', 12, G))
    o.append(line(190, ly, 220, ly, ACC, 2.2))
    o.append(txt(228, ly + 4, 'anatomical axes', 12, G))
    o.append(line(360, ly, 390, ly, ACC, 2, ' stroke-dasharray="6 4"'))
    o.append(txt(398, ly + 4, 'sensor to joint centre', 12, G))
    write('fig-5.svg', 700, 475, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 6: shank angular velocity
TO_S = 0.39


def shank_omega(s):
    s = s % 1.0
    v = 0.0
    for k in (-1, 0, 1):
        x = s + k
        v += (720 * gauss(x, 0.66, 0.09) - 280 * gauss(x, 0.39, 0.035) - 330 * gauss(x, 0.015, 0.012)
              + 120 * gauss(x, 0.20, 0.08) - 140 * gauss(x, 0.93, 0.04))
    return v


def fig6():
    o = []
    T = 0.72
    t0, t1 = -0.08, 2 * T
    X0, X1 = 90, 600
    X = lambda t: X0 + (t - t0) / (t1 - t0) * (X1 - X0)
    yt, ph = 40, 280
    for k in range(2):
        xa, xb = X((k + 0.015) * T), X(k * T + TO_S * T)
        o.append(f'<rect x="{xa:.1f}" y="{yt}" width="{xb - xa:.1f}" height="{ph}" fill="#f2f2f2"/>')
    Y = axes_panel(o, X0, X1, yt, ph, -400, 800, 200, label='shank angular velocity, mediolateral (°/s)')
    ts = [t0 + (t1 - t0) * i / 600 for i in range(601)]
    o.append(poly([(X(t), Y(shank_omega(t / T))) for t in ts], 'none', ACC, 2.6, False))
    for k in range(2):
        for s, lab, dy in ((0.015, 'touchdown', 4), (0.39, 'toe-off', 22), (0.66, 'mid-swing', -12)):
            tt = (k + s) * T
            if tt > t1:
                continue
            v = shank_omega(s)
            o.append(circ(X(tt), Y(v), 4.5, '#fff', ACC, 2))
            if lab == 'touchdown':
                o.append(txt(X(tt) - 9, Y(v) + dy, lab, 11, ACCT, 'end', 700))
            else:
                o.append(txt(X(tt), Y(v) + dy, lab, 11, ACCT if lab != 'mid-swing' else G, 'middle', 700))
    o.append(txt(X(TO_S * T / 2), yt + 16, 'stance', 11.5, G, 'middle', 700))
    o.append(txt(X(T + TO_S * T / 2), yt + 16, 'stance', 11.5, G, 'middle', 700))
    time_axis(o, X, X0, X1, yt + ph, [0, 0.25, 0.5, 0.75, 1.0, 1.25], 'time (s)', '{:.2f}')
    write('fig-6.svg', 700, yt + ph + 50, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
