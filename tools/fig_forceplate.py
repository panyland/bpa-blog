"""Figures for the Part 9 post 'Force plates and inverse dynamics'. Drawing helpers come from fig_motion.py.
Run from the repo root: python3 tools/fig_forceplate.py
  -> fig-1.svg  Force plate in oblique view: four corner sensors, axes, GRF vector at the centre of pressure
  -> fig-2.svg  Schematic GRF of a heel-striking runner (~4 m/s), stance T = 0.24 s, s = t/T:
                Fz = 2.6 sin(pi s) + 0.85 exp(-((t - 0.030)/0.007)^2/2)  (BW)
                Fy = -0.42 sin(2 pi s)  (braking then propulsion, equal impulses)
                Fx = 0.06 sin(pi s) - 0.035 sin(3 pi s)
  -> fig-3.svg  Centre of pressure path under a right foot (seen from above), heel strike vs forefoot strike
  -> fig-4.svg  Exploded free body diagrams of foot, shank and thigh (bottom-up inverse dynamics)
  -> fig-5.svg  Schematic sagittal moments (Nm/kg) and powers (W/kg) at ankle, knee and hip over a running stance,
                built from Gaussian bumps (see JOINTS) times a window sin(pi s)^0.4
  -> fig-6.svg  Schematic CMJ joint powers from -0.8 s to take-off; positive work shares are integrated from the curves
  -> fig-7.svg  Schematic knee moment in the first 100 ms of stance: same cut-off vs forces 50 Hz / kinematics 6 Hz
                (false peak = Gaussian, 2.2 Nm/kg at 25 ms, sd 6 ms)"""

import math
from fig_motion import txt, line, circ, poly, defs, arrow, unit, G, LG, FONT

DIR = 'posts/force-plates-and-inverse-dynamics/'
ACC = '#5d7189'
ACCL = '#dfe5ec'
ACCT = '#4d5f75'
BODY = '#f1f1f1'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{defs()}{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def sub(x, y, main, s, size=13, col=G, anchor='start', weight=700):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}" '
            f'font-weight="{weight}">{main}<tspan dy="4" font-size="{size * 0.75:.1f}">{s}</tspan></text>')


def gauss(x, mu, sd):
    return math.exp(-0.5 * ((x - mu) / sd) ** 2)


def arc_arrow(cx, cy, r, a0, a1, col=ACC, w=2.2):
    n = 16
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    mk = 'aa' if col == ACC else 'ag'
    return poly(pts, 'none', col, w, False, f' marker-end="url(#{mk})"')


def axes_panel(o, x0, x1, yt, h, lo, hi, tick, fmt='{:g}', zero=True, label=None):
    Y = lambda v: yt + h - (v - lo) / (hi - lo) * h
    if zero and lo < 0 < hi:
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


# ---------------------------------------------------------------- fig 1: force plate
def fig1():
    o = []
    P = lambda x, y, z: (330 + x + 0.62 * y, 250 - z - 0.36 * y)
    W, D, T = 380, 260, 34
    hx, hy = W / 2, D / 2
    # sensors under the corners (drawn first, partly hidden)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (hx - 34), sy * (hy - 30)
            cx, cy = P(x, y, -T)
            o.append(f'<rect x="{cx - 16:.1f}" y="{cy - 4:.1f}" width="32" height="26" fill="{ACCL}" stroke="{ACC}" stroke-width="1.6"/>')
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy + 22:.1f}" rx="16" ry="6" fill="{ACCL}" stroke="{ACC}" stroke-width="1.6"/>')
    # plate sides and top
    top = [P(-hx, -hy, 0), P(hx, -hy, 0), P(hx, hy, 0), P(-hx, hy, 0)]
    front = [P(-hx, -hy, 0), P(hx, -hy, 0), P(hx, -hy, -T), P(-hx, -hy, -T)]
    side = [P(hx, -hy, 0), P(hx, hy, 0), P(hx, hy, -T), P(hx, -hy, -T)]
    o.append(poly(front, '#e6e6e6', G, 1.6))
    o.append(poly(side, '#d9d9d9', G, 1.6))
    o.append(poly(top, '#f7f7f7', G, 1.8))
    # sensors visible in front: redraw the two front ones on top of the front face
    for sx in (-1, 1):
        x, y = sx * (hx - 34), -(hy - 30)
        cx, cy = P(x, y, -T)
        o.append(f'<rect x="{cx - 16:.1f}" y="{cy - 4:.1f}" width="32" height="26" fill="{ACCL}" stroke="{ACC}" stroke-width="1.6"/>')
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy + 22:.1f}" rx="16" ry="6" fill="{ACCL}" stroke="{ACC}" stroke-width="1.6"/>')
    # sensor positions marked on the top surface (dashed)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = P(sx * (hx - 34), sy * (hy - 30), 0)
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="14" ry="6" fill="none" stroke="{LG}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    # axes at the centre
    O = P(0, 0, 0)
    for (dx, dy, dz), lab in (((120, 0, 0), 'x'), ((0, 140, 0), 'y'), ((0, 0, 110), 'z')):
        e = P(dx, dy, dz)
        o.append(arrow(*O, *e, G, 1.6))
        o.append(txt(e[0] + 8, e[1] + 4, lab, 13, G, 'start', 700, italic=True))
    o.append(txt(O[0] - 10, O[1] + 18, 'origin', 11, G, 'end'))
    # centre of pressure and GRF
    cop = P(-95, -40, 0)
    tip = P(-120, -55, 190)
    o.append(arrow(*cop, *tip, ACC, 4, 'aa'))
    o.append(circ(*cop, 6, ACC))
    o.append(txt(cop[0] - 12, cop[1] + 22, 'centre of pressure', 12, ACCT, 'end', 700))
    o.append(txt(tip[0] - 12, tip[1] + 10, 'ground reaction force', 12, ACCT, 'end', 700))
    o.append(txt(tip[0] - 12, tip[1] + 26, 'Fx, Fy, Fz', 12, G, 'end'))
    # sensor label
    s = P(hx - 34, -(hy - 30), -T)
    o.append(txt(s[0] + 30, s[1] + 22, 'force sensor (3 components)', 12, ACCT, 'start'))
    o.append(txt(560, 70, 'plate output:', 12, G, 'start', 700))
    o.append(txt(560, 88, 'forces Fx, Fy, Fz', 12, G))
    o.append(txt(560, 104, 'moments Mx, My, Mz', 12, G))
    write('fig-1.svg', 700, 372, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 2: GRF
TST = 0.24


def grf(t):
    s = t / TST
    fz = 2.6 * math.sin(math.pi * s) + 0.85 * gauss(t, 0.030, 0.007)
    fy = -0.42 * math.sin(2 * math.pi * s)
    fx = 0.06 * math.sin(math.pi * s) - 0.035 * math.sin(3 * math.pi * s)
    return fz, fy, fx


def fig2():
    o = []
    X0, X1 = 110, 560
    X = lambda t: X0 + t / TST * (X1 - X0)
    ts = [TST * i / 240 for i in range(241)]
    data = [grf(t) for t in ts]
    # vertical panel
    Y = axes_panel(o, X0, X1, 40, 190, 0, 3, 0.5, label='vertical (BW)')
    o.append(poly([(X(t), Y(d[0])) for t, d in zip(ts, data)], 'none', ACC, 2.6, False))
    o.append(txt(X(0.030) + 10, Y(1.95), 'impact peak', 11.5, G))
    o.append(txt(X(0.12), Y(2.6) - 10, 'active peak', 11.5, G, 'middle'))
    # horizontal panel
    yt = 290
    Y2 = axes_panel(o, X0, X1, yt, 150, -0.6, 0.6, 0.3, '{:.1f}', label='horizontal (BW)')
    brk = [(X(t), Y2(d[1])) for t, d in zip(ts, data) if t <= TST / 2]
    prp = [(X(t), Y2(d[1])) for t, d in zip(ts, data) if t >= TST / 2]
    o.append(poly(brk + [(X(TST / 2), Y2(0)), (X(0), Y2(0))], '#e4e4e4', 'none', 0))
    o.append(poly(prp + [(X(TST), Y2(0)), (X(TST / 2), Y2(0))], ACCL, 'none', 0))
    o.append(poly([(X(t), Y2(d[1])) for t, d in zip(ts, data)], 'none', G, 2.2, False))
    o.append(poly([(X(t), Y2(d[2])) for t, d in zip(ts, data)], 'none', ACC, 2, False, ' stroke-dasharray="6 4"'))
    o.append(txt(X(0.06), Y2(-0.2) + 4, 'braking', 12, G, 'middle', 700))
    o.append(txt(X(0.18), Y2(0.2) + 4, 'propulsion', 12, ACCT, 'middle', 700))
    yb = yt + 150
    o.append(line(X0, yb, X1, yb, G, 1.4))
    for k in range(0, 5):
        t = k * 0.06
        o.append(line(X(t), yb, X(t), yb + 5, G, 1.2))
        o.append(txt(X(t), yb + 19, f'{t:.2f}', 11, G, 'middle'))
    o.append(txt((X0 + X1) / 2, yb + 38, 'time from touchdown (s)', 12, G, 'middle', 700))
    lx, ly = X1 + 20, yt + 20
    o.append(line(lx, ly, lx + 26, ly, G, 2.2))
    o.append(txt(lx + 32, ly + 4, 'anteroposterior', 12, G))
    o.append(line(lx, ly + 22, lx + 26, ly + 22, ACC, 2, ' stroke-dasharray="6 4"'))
    o.append(txt(lx + 32, ly + 26, 'mediolateral', 12, G))
    write('fig-2.svg', 700, yb + 50, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 3: centre of pressure
def foot_outline(cx, top):
    """Right foot seen from above, toes up; medial (big toe) side on the left."""
    L = 300
    y = lambda f: top + f * L
    d = (f'M{cx - 10:.1f} {y(1.0):.1f} '
         f'C{cx - 50:.1f} {y(1.0):.1f} {cx - 52:.1f} {y(0.88):.1f} {cx - 46:.1f} {y(0.78):.1f} '
         f'C{cx - 38:.1f} {y(0.62):.1f} {cx - 36:.1f} {y(0.5):.1f} {cx - 52:.1f} {y(0.36):.1f} '
         f'C{cx - 64:.1f} {y(0.26):.1f} {cx - 62:.1f} {y(0.16):.1f} {cx - 50:.1f} {y(0.12):.1f} '
         f'C{cx - 30:.1f} {y(0.08):.1f} {cx + 30:.1f} {y(0.14):.1f} {cx + 46:.1f} {y(0.22):.1f} '
         f'C{cx + 56:.1f} {y(0.30):.1f} {cx + 52:.1f} {y(0.42):.1f} {cx + 44:.1f} {y(0.56):.1f} '
         f'C{cx + 38:.1f} {y(0.70):.1f} {cx + 42:.1f} {y(0.84):.1f} {cx + 34:.1f} {y(0.93):.1f} '
         f'C{cx + 24:.1f} {y(1.0):.1f} {cx + 8:.1f} {y(1.0):.1f} {cx - 10:.1f} {y(1.0):.1f} Z')
    o = [f'<path d="{d}" fill="{BODY}" stroke="{G}" stroke-width="1.6"/>']
    toes = [(-40, 0.04, 17, 21), (-12, 0.035, 9, 11), (6, 0.05, 8, 10), (22, 0.075, 7, 9), (36, 0.105, 7, 8)]
    for dx, f, rx, ry in toes:
        o.append(f'<ellipse cx="{cx + dx:.1f}" cy="{y(f):.1f}" rx="{rx}" ry="{ry}" fill="{BODY}" stroke="{G}" stroke-width="1.4"/>')
    return '\n'.join(o), y


def fig3():
    o = []
    paths = {
        'heel strike': [(18, 0.93), (20, 0.86), (24, 0.74), (28, 0.6), (26, 0.46), (16, 0.34), (2, 0.27),
                        (-10, 0.23), (-20, 0.2), (-28, 0.17), (-33, 0.14), (-36, 0.11), (-38, 0.08)],
        'forefoot strike': [(26, 0.32), (22, 0.36), (18, 0.38), (14, 0.37), (6, 0.33), (-4, 0.28), (-12, 0.24),
                            (-20, 0.2), (-26, 0.17), (-31, 0.14), (-35, 0.11), (-38, 0.08)],
    }
    for k, (name, pts) in enumerate(paths.items()):
        cx = 200 + k * 300
        fo, y = foot_outline(cx, 50)
        o.append(fo)
        xy = [(cx + dx, y(f)) for dx, f in pts]
        o.append(poly(xy, 'none', ACC, 1.6, False))
        for i, (x, yy) in enumerate(xy):
            o.append(circ(x, yy, 5 if i in (0, len(xy) - 1) else 3.6, ACC))
        o.append(txt(cx, 390, name, 14, G, 'middle', 700))
        x, yy = xy[0]
        o.append(txt(x + 46, yy + 4, 'touchdown', 11.5, ACCT, 'start'))
        o.append(line(x + 42, yy, x + 8, yy, ACC, 1))
        x, yy = xy[-1]
        o.append(txt(x - 30, yy - 30, 'push-off', 11.5, ACCT, 'end'))
        o.append(line(x - 28, yy - 26, x - 5, yy - 5, ACC, 1))
    o.append(txt(200, 30, 'medial', 11, G, 'end'))
    o.append(txt(260, 30, 'lateral', 11, G, 'start'))
    write('fig-3.svg', 700, 410, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 4: exploded free body diagrams
def capsule(p, q, r0, r1, fill=BODY, stroke=G):
    ux, uy = unit(q[0] - p[0], q[1] - p[1])
    nx, ny = -uy, ux
    return poly([(p[0] + nx * r0, p[1] + ny * r0), (q[0] + nx * r1, q[1] + ny * r1),
                 (q[0] - nx * r1, q[1] - ny * r1), (p[0] - nx * r0, p[1] - ny * r0)], fill, stroke, 1.6)


def fig4():
    o = []
    hip, knee, ankle = (250, 60), (290, 200), (250, 330)
    toe, heel = (330, 352), (222, 352)
    gap1, gap2 = 85, 170          # shank and foot are shifted down
    sh = lambda p, d: (p[0], p[1] + d)
    k1, a1 = sh(knee, gap1), sh(ankle, gap1)
    a2, t2, h2 = sh(ankle, gap2), sh(toe, gap2), sh(heel, gap2)
    o.append(capsule(hip, knee, 30, 20))
    o.append(capsule(k1, a1, 20, 11))
    o.append(poly([h2, (a2[0] - 14, a2[1] - 4), (a2[0] + 14, a2[1] - 6), t2, (t2[0], t2[1] + 6),
                   (h2[0] + 2, h2[1] + 8)], BODY, G, 1.6))
    for p in (hip, knee, k1, a1, a2):
        o.append(circ(*p, 4.5, '#fff', G, 1.8))

    def com(p, q, f):
        return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)

    def weight(c, L, lab):
        o.append(circ(*c, 4, G))
        o.append(arrow(c[0], c[1], c[0], c[1] + L, G, 2))
        o.append(txt(c[0] + 6, c[1] + L - 2, 'mg', 12, G, 'start', None, italic=True))

    weight(com(hip, knee, 0.43), 44, '')
    weight(com(k1, a1, 0.43), 32, '')
    weight((a2[0] + 18, a2[1] + 8), 24, '')
    # foot: GRF at CoP, ankle force and moment
    cop = (t2[0] - 30, t2[1] + 8)
    o.append(arrow(cop[0], cop[1] + 70, cop[0] - 6, cop[1] + 4, ACC, 3.6, 'aa'))
    o.append(circ(*cop, 4, ACC))
    o.append(txt(cop[0] + 10, cop[1] + 62, 'ground reaction force', 12, ACCT, 'start', 700))
    o.append(txt(cop[0] + 10, cop[1] + 78, 'at the centre of pressure', 12, G, 'start'))
    # ankle on foot (shank pushes down) and moment
    o.append(arrow(a2[0] + 2, a2[1] - 58, a2[0], a2[1] - 8, ACC, 2.6, 'aa'))
    o.append(arc_arrow(*a2, 24, 200, 330))
    o.append(sub(a2[0] - 30, a2[1] - 44, 'F', 'ankle', 13, ACCT, 'end'))
    o.append(sub(a2[0] - 30, a2[1] + 2, 'M', 'ankle', 13, ACCT, 'end'))
    # shank: reversed ankle loads at the distal end, knee loads at the proximal end
    o.append(arrow(a1[0], a1[1] + 50, a1[0] + 1, a1[1] + 8, G, 2.4))
    o.append(arc_arrow(*a1, 22, 150, 20, G))
    o.append(sub(a1[0] + 30, a1[1] + 40, '−F', 'ankle', 13, G, 'start'))
    o.append(sub(a1[0] + 30, a1[1] - 2, '−M', 'ankle', 13, G, 'start'))
    o.append(arrow(k1[0] - 2, k1[1] - 52, k1[0], k1[1] - 8, ACC, 2.6, 'aa'))
    o.append(arc_arrow(*k1, 26, 200, 320))
    o.append(sub(k1[0] - 32, k1[1] - 34, 'F', 'knee', 13, ACCT, 'end'))
    o.append(sub(k1[0] - 32, k1[1] + 6, 'M', 'knee', 13, ACCT, 'end'))
    # thigh: reversed knee loads, hip loads
    o.append(arrow(knee[0], knee[1] + 46, knee[0] + 1, knee[1] + 8, G, 2.4))
    o.append(arc_arrow(*knee, 22, 140, 20, G))
    o.append(sub(knee[0] + 30, knee[1] + 34, '−F', 'knee', 13, G, 'start'))
    o.append(sub(knee[0] + 30, knee[1] - 4, '−M', 'knee', 13, G, 'start'))
    o.append(arrow(hip[0] + 2, hip[1] - 50, hip[0], hip[1] - 8, ACC, 2.6, 'aa'))
    o.append(arc_arrow(*hip, 26, 200, 320))
    o.append(sub(hip[0] - 32, hip[1] - 26, 'F', 'hip', 13, ACCT, 'end'))
    o.append(sub(hip[0] - 32, hip[1] + 12, 'M', 'hip', 13, ACCT, 'end'))
    # steps on the right
    sx = 470
    steps = [(a2[1] - 10, '1', 'foot', 'GRF known → solve the ankle'),
             (a1[1] - 70, '2', 'shank', 'ankle known → solve the knee'),
             (knee[1] - 80, '3', 'thigh', 'knee known → solve the hip')]
    for yy, n, seg, s in steps:
        o.append(circ(sx, yy, 13, ACCL, ACC, 1.6))
        o.append(txt(sx, yy + 5, n, 13, ACCT, 'middle', 700))
        o.append(txt(sx + 22, yy - 2, seg, 13, G, 'start', 700))
        o.append(txt(sx + 22, yy + 14, s, 12, G))
    o.append(arrow(sx, steps[0][0] - 18, sx, steps[1][0] + 18, ACC, 2, 'aa'))
    o.append(arrow(sx, steps[1][0] - 18, sx, steps[2][0] + 18, ACC, 2, 'aa'))
    # legend
    ly = 640
    o.append(line(40, ly, 70, ly, ACC, 2.6))
    o.append(txt(78, ly + 4, 'solved at this step', 12, G))
    o.append(line(240, ly, 270, ly, G, 2.4))
    o.append(txt(278, ly + 4, 'known from the step below (reversed)', 12, G))
    write('fig-4.svg', 700, 660, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 5: running moments and powers
def win(s):
    return max(0.0, math.sin(math.pi * s)) ** 0.4


JOINTS = [
    ('ankle', lambda s: 2.8 * math.sin(math.pi * s) ** 1.5,
     lambda s: win(s) * (-6 * gauss(s, 0.30, 0.12) + 15 * gauss(s, 0.72, 0.11))),
    ('knee', lambda s: win(s) * (2.7 * gauss(s, 0.40, 0.17) - 0.5 * gauss(s, 0.04, 0.03)),
     lambda s: win(s) * (-12 * gauss(s, 0.22, 0.10) + 7 * gauss(s, 0.62, 0.12))),
    ('hip', lambda s: win(s) * (1.8 * gauss(s, 0.15, 0.10) - 1.2 * gauss(s, 0.80, 0.13)),
     lambda s: win(s) * (4 * gauss(s, 0.18, 0.09) - 4 * gauss(s, 0.70, 0.12))),
]


def fig5():
    o = []
    cw, cg, x0 = 170, 52, 80
    ph, top, rg = 150, 50, 60
    for j, (name, mom, pw) in enumerate(JOINTS):
        X0 = x0 + j * (cw + cg)
        X = lambda s, X0=X0: X0 + s * cw
        ss = [i / 200 for i in range(201)]
        Ym = axes_panel(o, X0, X0 + cw, top, ph, -1, 3, 1)
        o.append(poly([(X(s), Ym(mom(s))) for s in ss], 'none', ACC, 2.4, False))
        o.append(txt(X0 + cw / 2, top - 22, name, 14, ACCT, 'middle', 700))
        yt = top + ph + rg
        Yp = axes_panel(o, X0, X0 + cw, yt, ph, -15, 15, 5)
        pts = [(X(s), Yp(pw(s))) for s in ss]
        neg = [(x, min(y, Yp(0))) for x, y in pts]
        posi = [(x, max(y, Yp(0))) for x, y in pts]
        o.append(poly(posi + [(X(1), Yp(0)), (X(0), Yp(0))], '#e4e4e4', 'none', 0))
        o.append(poly(neg + [(X(1), Yp(0)), (X(0), Yp(0))], ACCL, 'none', 0))
        o.append(poly(pts, 'none', ACC, 2.4, False))
        yb = yt + ph
        o.append(line(X0, yb, X0 + cw, yb, G, 1.4))
        for p in (0, 50, 100):
            o.append(line(X(p / 100), yb, X(p / 100), yb + 5, G, 1.2))
            o.append(txt(X(p / 100), yb + 19, str(p), 11, G, 'middle'))
    o.append(txt(x0 - 52, top + ph / 2, 'moment (Nm/kg)', 12, G, 'middle', 700, rot=-90))
    o.append(txt(x0 - 52, top + ph + rg + ph / 2, 'power (W/kg)', 12, G, 'middle', 700, rot=-90))
    yb = top + 2 * ph + rg
    o.append(txt(350, yb + 40, 'stance (%)', 12, G, 'middle', 700))
    o.append(txt(x0 + 6, top + 14, 'extensor', 10.5, G))
    X0 = x0
    o.append(txt(X0 + 6, top + ph + rg + 14, 'generation', 10.5, ACCT))
    o.append(txt(X0 + 6, top + 2 * ph + rg - 6, 'absorption', 10.5, G))
    write('fig-5.svg', 700, yb + 52, '\n'.join(o) + '\n')


# ---------------------------------------------------------------- fig 6: CMJ joint powers
CMJ = [
    ('hip', G, '', lambda t: -6 * gauss(t, -0.46, 0.09) + 12 * gauss(t, -0.17, 0.09)),
    ('knee', ACC, '', lambda t: -7 * gauss(t, -0.42, 0.08) + 18 * gauss(t, -0.12, 0.075)),
    ('ankle', ACC, ' stroke-dasharray="6 4"', lambda t: -3 * gauss(t, -0.42, 0.08) + 16 * gauss(t, -0.05, 0.045)),
]


def fig6():
    o = []
    X0, X1 = 90, 500
    T0 = -0.8
    X = lambda t: X0 + (t - T0) / (0 - T0) * (X1 - X0)
    o.append(f'<rect x="{X(T0):.1f}" y="50" width="{X(-0.3) - X(T0):.1f}" height="300" fill="#f5f5f5"/>')
    Y = axes_panel(o, X0, X1, 50, 300, -10, 20, 5, label='joint power (W/kg)')
    ts = [T0 + i * (0 - T0) / 400 for i in range(401)]
    work = {}
    dt = (0 - T0) / 400
    for name, col, ex, f in CMJ:
        o.append(poly([(X(t), Y(f(t) * min(1, (t - T0) / 0.15))) for t in ts], 'none', col, 2.4, False, ex))
        work[name] = sum(max(0, f(t)) for t in ts) * dt
        tp = max(ts, key=f)
        dx = {'hip': -22, 'knee': 0, 'ankle': 14}[name]
        o.append(txt(X(tp) + dx, Y(f(tp)) - 10, name, 12, col, 'middle', 700))
    o.append(line(X1, 50, X1, 350, G, 1.2, ' stroke-dasharray="3 3"'))
    o.append(txt(X1, 368, 'take-off', 11, G, 'middle'))
    o.append(txt(X(-0.55), 336, 'downward phase', 12, G, 'middle', 700))
    o.append(txt(X(-0.15), 336, 'upward phase', 12, G, 'middle', 700))
    for k in range(0, 9, 2):
        t = T0 + k * 0.1
        o.append(line(X(t), 350, X(t), 355, G, 1.2))
        o.append(txt(X(t), 386 if abs(t) < 1e-9 else 369, f'{t:.1f}'.replace('-', '−'), 11, G, 'middle'))
    o.append(txt((X0 + X1) / 2, 400, 'time relative to take-off (s)', 12, G, 'middle', 700))
    # work share bar
    tot = sum(work.values())
    bx, by, bw, bh = 590, 70, 44, 270
    y = by
    o.append(txt(bx + bw / 2, by - 30, 'share of', 12, G, 'middle', 700))
    o.append(txt(bx + bw / 2, by - 14, 'positive work', 12, G, 'middle', 700))
    fills = {'hip': '#cfcfcf', 'knee': ACC, 'ankle': ACCL}
    for name, col, ex, f in CMJ:
        h = work[name] / tot * bh
        pct = round(work[name] / tot * 100 / 5) * 5
        o.append(f'<rect x="{bx}" y="{y:.1f}" width="{bw}" height="{h:.1f}" fill="{fills[name]}" stroke="{G}" stroke-width="1.4"/>')
        o.append(txt(bx - 10, y + h / 2 + 4, name, 12, G, 'end', 700))
        o.append(txt(bx + bw + 8, y + h / 2 + 4, f'~{pct} %', 12, G))
        y += h
    write('fig-6.svg', 700, 412, '\n'.join(o) + '\n')
    print({k: round(v / tot * 100) for k, v in work.items()})


# ---------------------------------------------------------------- fig 7: filtering artefact
def fig7():
    o = []
    X0, X1 = 100, 520
    X = lambda t: X0 + t / 0.1 * (X1 - X0)
    Y = axes_panel(o, X0, X1, 40, 260, -1, 4, 1, label='knee extensor moment (Nm/kg)')
    ts = [0.1 * i / 300 for i in range(301)]
    good = lambda t: -0.5 * gauss(t, 0.008, 0.006) + 2.7 * (1 - math.exp(-((t / 0.045) ** 2)))
    bad = lambda t: good(t) + 2.2 * gauss(t, 0.025, 0.006)
    o.append(poly([(X(t), Y(bad(t))) for t in ts], 'none', LG, 2.4, False))
    o.append(poly([(X(t), Y(good(t))) for t in ts], 'none', ACC, 2.6, False))
    o.append(txt(X(0.025) + 14, Y(bad(0.025)) + 4, 'false peak', 12, G, 'start', 700))
    yb = 300
    o.append(line(X0, yb, X1, yb, G, 1.4))
    for k in range(0, 6):
        t = k * 0.02
        o.append(line(X(t), yb, X(t), yb + 5, G, 1.2))
        o.append(txt(X(t), yb + 19, str(int(round(t * 1000))), 11, G, 'middle'))
    o.append(txt((X0 + X1) / 2, yb + 38, 'time from touchdown (ms)', 12, G, 'middle', 700))
    lx, ly = X1 + 20, 80
    o.append(line(lx, ly, lx + 26, ly, LG, 2.4))
    o.append(txt(lx + 32, ly - 4, 'forces 50 Hz,', 12, G))
    o.append(txt(lx + 32, ly + 12, 'kinematics 6 Hz', 12, G))
    o.append(line(lx, ly + 44, lx + 26, ly + 44, ACC, 2.6))
    o.append(txt(lx + 32, ly + 40, 'same cut-off', 12, G))
    o.append(txt(lx + 32, ly + 56, 'for both', 12, G))
    write('fig-7.svg', 700, yb + 50, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
    fig7()
