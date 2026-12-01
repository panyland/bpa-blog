"""Figures for 'The stretch-shortening cycle'.
Run from the repo root: python3 tools/fig_ssc.py
  -> posts/the-stretch-shortening-cycle/fig-1.svg  squat jump vs countermovement jump force curves (aligned at take-off)
  -> posts/the-stretch-shortening-cycle/fig-2.svg  muscle-tendon unit, tendon and fascicle length changes in a running step
Force is in body weights (BW). Jump heights come from integrating the curves, so the two jumps are physically consistent."""
import math

DIR = 'posts/the-stretch-shortening-cycle/'
ACC = '#c46f6f'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
GRAV = 9.81
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>')


def pchip(pts, t):
    """Monotone cubic interpolation (no overshoot)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    n = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0.0] * (n - 2) + [d[-1]]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    if t >= xs[-1]:
        return ys[-1]
    if t <= xs[0]:
        return ys[0]
    i = max(k for k in range(n - 1) if xs[k] <= t)
    s = (t - xs[i]) / h[i]
    h00, h10, h01, h11 = 2*s**3 - 3*s**2 + 1, s**3 - 2*s**2 + s, -2*s**3 + 3*s**2, s**3 - s**2
    return h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1]


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


# ---------------- Figure 1: SJ vs CMJ ----------------
# Times relative to take-off (s). CMJ as in the Newton post, shifted so take-off is at 0.
CMJ = [(t - 0.985, f) for t, f in [(0, 1), (0.25, 1), (0.33, 0.78), (0.42, 0.36), (0.50, 0.52), (0.57, 1.0),
                                    (0.63, 1.75), (0.70, 2.25), (0.78, 2.32), (0.86, 2.12), (0.92, 1.45),
                                    (0.96, 0.6), (0.985, 0)]]
SJ_SHAPE = [(-0.75, 1), (-0.45, 1), (-0.38, 1.25), (-0.30, 1.75), (-0.21, 2.0), (-0.13, 1.95), (-0.07, 1.4),
            (-0.03, 0.6), (0, 0)]
TARGET_RATIO = 1.10   # CMJ height / SJ height
DT = 0.001
T0 = -0.75


def integrate(pts):
    ts = [T0 + i * DT for i in range(int(-T0 / DT) + 1)]
    F = [pchip(pts, t) for t in ts]
    v, vs = 0.0, []
    for f in F:
        vs.append(v)
        v += GRAV * (f - 1) * DT
    return ts, F, vs, v


ts, Fc, vc, v_cmj = integrate(CMJ)


def sj_points(k):
    """Squat jump curve with the force above body weight scaled by k."""
    return [(t, 1 + k * (f - 1) if f > 1 else f) for t, f in SJ_SHAPE]


lo, hi = 0.3, 1.5                       # bisect k so that the CMJ is TARGET_RATIO times higher
for _ in range(40):
    k = (lo + hi) / 2
    v = integrate(sj_points(k))[3]
    if v_cmj**2 / v**2 > TARGET_RATIO:
        lo = k
    else:
        hi = k
SJ = sj_points(k)
_, Fs, vss, v_sj = integrate(SJ)
i_min = min(range(len(ts)), key=lambda i: vc[i])
t_low_cmj = next(ts[i] for i in range(i_min, len(ts)) if vc[i] >= 0)   # lowest point: upward movement starts
t_up_sj = next(ts[i] for i in range(len(ts)) if Fs[i] > 1.001)          # SJ: upward movement starts
h_cmj, h_sj = v_cmj**2 / (2 * GRAV), v_sj**2 / (2 * GRAV)
print(f'CMJ {100 * h_cmj:.1f} cm, SJ {100 * h_sj:.1f} cm, ratio {h_cmj / h_sj:.2f}, SJ scale k = {k:.2f}')

X0, X1, YB, YT = 80, 640, 470, 250      # YT = 2.5 BW
X = lambda t: X0 + (X1 - X0) * (t - T0) / (0.12 - T0)
Y = lambda f: YB - (YB - YT) * f / 2.5
GROUND = 150


def stick(x, depth, arm, air=0.0, toe=0.0):
    """Side-view stick figure facing right (same as tools/fig_cmj.py)."""
    L, T = 26, 32
    a1, a2, a3 = math.radians(32 * depth), math.radians(80 * depth), math.radians(8 + 38 * depth)
    ank = (x, GROUND - 3 - air)
    kne = (ank[0] + L * math.sin(a1), ank[1] - L * math.cos(a1))
    hip = (kne[0] - L * math.sin(a2), kne[1] - L * math.cos(a2))
    sho = (hip[0] + T * math.sin(a3), hip[1] - T * math.cos(a3))
    head = (sho[0] + 10 * math.sin(a3), sho[1] - 10 * math.cos(a3))
    ar = math.radians(arm)
    elb = (sho[0] + 15 * math.sin(ar), sho[1] + 15 * math.cos(ar))
    ar2 = ar + math.radians(15)
    hand = (elb[0] + 14 * math.sin(ar2), elb[1] + 14 * math.cos(ar2))
    tr = math.radians(toe)
    toe_pt = (ank[0] + 11 * math.cos(tr), ank[1] + 11 * math.sin(tr) + 3)
    return (f'<path d="{path([toe_pt, ank, kne, hip, sho])}"/><path d="{path([sho, elb, hand])}"/>'
            f'<circle cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="7" fill="#fff"/>')


def arrow(x1, x2, y):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#bbb" stroke-width="2" marker-end="url(#ag)"/>'


# stick figure rows: squat jump on the left, countermovement jump on the right
sj_figs = [stick(110, 1.0, -55), stick(190, 0.45, 60), stick(265, 0, 145, air=26, toe=55)]
cmj_figs = [stick(380, 0, 0), stick(455, 1.0, -55), stick(535, 0.45, 60), stick(610, 0, 145, air=26, toe=55)]

svg1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 530" width="700" height="530">
<defs>{MARK}</defs>
<rect width="700" height="530" fill="#fff"/>
<line x1="80" y1="{GROUND}" x2="300" y2="{GROUND}" stroke="#ccc" stroke-width="2"/>
<line x1="355" y1="{GROUND}" x2="645" y2="{GROUND}" stroke="#ccc" stroke-width="2"/>
<g fill="none" stroke="{ACC}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">{''.join(sj_figs)}</g>
<g fill="none" stroke="{G}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">{''.join(cmj_figs)}</g>
{arrow(138, 162, 105)}{arrow(215, 240, 105)}{arrow(400, 425, 105)}{arrow(483, 508, 105)}{arrow(560, 585, 105)}
<g fill="none" stroke-linecap="round">
<line x1="{X0}" y1="{YB}" x2="{X1 + 10}" y2="{YB}" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{YB}" x2="{X0}" y2="{YT - 20}" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{Y(1):.1f}" x2="{X1}" y2="{Y(1):.1f}" stroke="#999" stroke-width="1.5" stroke-dasharray="6 6"/>
<line x1="{X(0):.1f}" y1="{YT - 10}" x2="{X(0):.1f}" y2="{YB}" stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 5"/>
<path d="{path([(X(t), Y(f)) for t, f in zip(ts, Fs)])}" stroke="{ACC}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="{path([(X(t), Y(f)) for t, f in zip(ts, Fc)])}" stroke="{G}" stroke-width="3.5" stroke-linejoin="round"/>
</g>
<circle cx="{X(t_up_sj):.1f}" cy="{Y(pchip(SJ, t_up_sj)):.1f}" r="6" fill="{ACC}"/>
<circle cx="{X(t_low_cmj):.1f}" cy="{Y(pchip(CMJ, t_low_cmj)):.1f}" r="6" fill="{G}"/>
<g {FONT} font-size="14" fill="{G}">
<text x="190" y="180" text-anchor="middle" font-weight="600" fill="{ACC}">Squat jump</text>
<text x="495" y="180" text-anchor="middle" font-weight="600">Countermovement jump</text>
<text x="{X0 - 8}" y="{Y(1) + 5:.1f}" text-anchor="end">BW</text>
<text x="{X0 - 8}" y="{YB + 5}" text-anchor="end">0</text>
<text x="{X0 - 8}" y="{YT - 18}" text-anchor="end">Force</text>
<text x="{X1 + 10}" y="{YB + 24}" text-anchor="end">Time</text>
<text x="{X(0) + 6:.1f}" y="{YT - 2}">take-off</text>
<text x="{X(t_up_sj) - 10:.1f}" y="{Y(1) - 30:.1f}" text-anchor="end" fill="{ACC}" font-size="13">upward movement</text>
<text x="{X(t_up_sj) - 10:.1f}" y="{Y(1) - 14:.1f}" text-anchor="end" fill="{ACC}" font-size="13">starts at body weight</text>
<text x="{X(t_low_cmj) - 12:.1f}" y="{Y(pchip(CMJ, t_low_cmj)) - 20:.1f}" text-anchor="end" font-size="13">upward movement starts</text>
<text x="{X(t_low_cmj) - 12:.1f}" y="{Y(pchip(CMJ, t_low_cmj)) - 4:.1f}" text-anchor="end" font-size="13">at high force</text>
</g>
</svg>
'''
open(DIR + 'fig-1.svg', 'w').write(svg1)

# ---------------- Figure 2: MTU, tendon and fascicle length in running ----------------
# Schematic calf length changes (mm) over the ground contact (0 = touch-down, 1 = toe-off).
def tendon(p):
    return 11 * math.sin(math.pi * p) ** 1.3


def mtu(p):
    return 10 * math.sin(math.pi * p) - 5 * p ** 2


def fascicle(p):
    return mtu(p) - tendon(p)


X0, X1, Y0, YS = 90, 620, 250, 9.0       # Y0 = zero change, YS = px per mm
X = lambda p: X0 + (X1 - X0) * p
Y = lambda d: Y0 - YS * d
ps = [i / 400 for i in range(401)]
lines = [(mtu, G, '', 'muscle-tendon unit'), (tendon, ACC, ' stroke-dasharray="9 6"', 'tendon'),
         (fascicle, ACC, '', 'fascicles')]
p_peak = max(ps, key=mtu)

svg2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 420" width="700" height="420">
<defs>{MARK}</defs>
<rect width="700" height="420" fill="#fff"/>
<rect x="{X0}" y="40" width="{X(p_peak) - X0:.1f}" height="320" fill="#f2f2f2"/>
<g fill="none" stroke-linecap="round">
<line x1="{X0}" y1="{Y0}" x2="{X1 + 10}" y2="{Y0}" stroke="#999" stroke-width="1.5"/>
<line x1="{X0}" y1="360" x2="{X1 + 10}" y2="360" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="360" x2="{X0}" y2="30" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
{''.join(f'<path d="{path([(X(p), Y(f(p))) for p in ps])}" stroke="{c}" stroke-width="{4 if lab == "fascicles" else 3.5}"{d}/>' for f, c, d, lab in lines)}
</g>
<g {FONT} font-size="14" fill="{G}">
<text x="{(X0 + X(p_peak)) / 2:.1f}" y="62" text-anchor="middle" font-weight="600">braking</text>
<text x="{(X0 + X(p_peak)) / 2:.1f}" y="80" text-anchor="middle" font-size="13">unit lengthens</text>
<text x="{(X(p_peak) + X1) / 2:.1f}" y="62" text-anchor="middle" font-weight="600">push-off</text>
<text x="{(X(p_peak) + X1) / 2:.1f}" y="80" text-anchor="middle" font-size="13">unit shortens</text>
<text x="{X(0.30):.1f}" y="{Y(mtu(0.30)) - 12:.1f}" text-anchor="end" font-weight="600">muscle-tendon unit</text>
<text x="{X(0.62):.1f}" y="{Y(tendon(0.62)) - 12:.1f}" fill="{ACC}" font-weight="600">tendon</text>
<text x="{X(0.35):.1f}" y="{Y(fascicle(0.35)) + 30:.1f}" fill="{ACC}" font-weight="600">fascicles: nearly isometric</text>
<text x="{X0 - 8}" y="{Y0 + 5}" text-anchor="end">0</text>
<text x="{X0 + 10}" y="30">Length change</text>
<text x="{X0}" y="384" text-anchor="middle">touch-down</text>
<text x="{X1}" y="384" text-anchor="middle">toe-off</text>
<text x="{X1 + 10}" y="406" text-anchor="end">Ground contact</text>
</g>
</svg>
'''
open(DIR + 'fig-2.svg', 'w').write(svg2)
print('done')
