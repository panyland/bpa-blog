"""Countermovement jump figure: vertical GRF curve with shaded impulse and stick figures for each phase.
Run from the repo root: python3 tools/fig_cmj.py  ->  posts/newtons-laws-and-the-moving-body/fig-2.svg
Force is in body weights (BW). Phase boundaries come from integrating the curve, so the areas are physically consistent."""
import math

OUT = 'posts/newtons-laws-and-the-moving-body/fig-2.svg'
ACC = '#6f9ccc'
G = 9.81

# Control points (time s, force BW). Take-off when force reaches 0.
PTS = [(0, 1), (0.25, 1), (0.33, 0.78), (0.42, 0.36), (0.50, 0.52), (0.57, 1.0), (0.63, 1.75),
       (0.70, 2.25), (0.78, 2.32), (0.86, 2.12), (0.92, 1.45), (0.96, 0.6), (0.985, 0)]
T_END = 1.30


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
        return 0.0
    i = max(k for k in range(n - 1) if xs[k] <= t)
    s = (t - xs[i]) / h[i]
    h00, h10, h01, h11 = 2*s**3 - 3*s**2 + 1, s**3 - 2*s**2 + s, -2*s**3 + 3*s**2, s**3 - s**2
    return max(0.0, h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1])


# Integrate: a = g (F - 1), v = ∫a dt
DT = 0.001
ts = [i * DT for i in range(int(T_END / DT) + 1)]
F = [pchip(PTS, t) for t in ts]
v, vs = 0.0, []
for f in F:
    vs.append(v)
    v += G * (f - 1) * DT
t_start = 0.25
i_vmin = min(range(len(ts)), key=lambda i: vs[i] if ts[i] < 0.985 else 9)
t_vmin = ts[i_vmin]
t_low = next(ts[i] for i in range(i_vmin, len(ts)) if vs[i] >= 0)
t_off = PTS[-1][0]
v_off = vs[int(t_off / DT)]
print(f'v min at {t_vmin:.3f}s, lowest point at {t_low:.3f}s, take-off v = {v_off:.2f} m/s, '
      f'jump height = {100 * v_off**2 / (2 * G):.0f} cm')

# Layout
X0, X1 = 80, 650          # time axis
YB, YT = 430, 230         # force 0 and 2.5 BW
GROUND = 158              # stick figure ground line
X = lambda t: X0 + (X1 - X0) * t / T_END
Y = lambda f: YB - (YB - YT) * f / 2.5
yb = Y(1)


def path(points):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in points)


def area(cond):
    """Closed paths between the curve and the body weight line where cond(f) holds."""
    out, seg = [], []
    for t, f in zip(ts, F):
        if t > t_off:
            break
        if cond(f):
            seg.append((X(t), Y(f)))
        elif seg:
            out.append(seg)
            seg = []
    if seg:
        out.append(seg)
    return ''.join(path(s + [(s[-1][0], yb), (s[0][0], yb)]) + 'Z' for s in out if len(s) > 3)


def stick(x, depth, arm, air=0.0, toe=0.0):
    """Side-view stick figure facing right. depth 0 = standing, 1 = deepest squat.
    arm: arm angle from straight down in degrees (+ forward). air: lift off the ground in px."""
    L, T = 26, 32
    a1 = math.radians(32 * depth)          # shank lean forward
    a2 = math.radians(80 * depth)          # thigh lean back
    a3 = math.radians(8 + 38 * depth)      # torso lean forward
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
    return (f'<path d="{path([toe_pt, ank, kne, hip, sho])}"/>'
            f'<path d="{path([sho, elb, hand])}"/>'
            f'<circle cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="7" fill="#fff"/>')


phases = [('standing', 0, t_start), ('unweighting', t_start, t_vmin), ('braking', t_vmin, t_low),
          ('propulsion', t_low, t_off), ('flight', t_off, T_END)]
figs = [stick(X(0.12), 0, 0),
        stick(X((t_start + t_vmin) / 2) - 4, 0.55, -35),
        stick(X((t_vmin + t_low) / 2) - 4, 1.0, -55),
        stick(X((t_low + t_off) / 2) + 4, 0.45, 60),
        stick(X(1.13), 0, 145, air=26, toe=55)]

curve = path([(X(t), Y(f)) for t, f in zip(ts, F)])
pos, neg = area(lambda f: f > 1), area(lambda f: f < 1)
bounds = [t_start, t_vmin, t_low, t_off]

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 490" width="680" height="490">
<defs>
<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#999" stroke-width="2"/></pattern>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
</defs>
<rect width="680" height="490" fill="#fff"/>
<!-- phase boundaries -->
<g stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 5">
{''.join(f'<line x1="{X(t):.1f}" y1="{GROUND + 8}" x2="{X(t):.1f}" y2="{YB}"/>' for t in bounds)}
</g>
<!-- stick figures -->
<line x1="{X0}" y1="{GROUND}" x2="{X1}" y2="{GROUND}" stroke="#ccc" stroke-width="2"/>
<g fill="none" stroke="#444" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
{''.join(figs)}
</g>
<!-- impulse areas -->
<path d="{pos}" fill="{ACC}" fill-opacity="0.45"/>
<path d="{neg}" fill="url(#hatch)"/>
<!-- axes, body weight, curve -->
<g fill="none" stroke-linecap="round">
<line x1="{X0}" y1="{YB}" x2="{X1 + 10}" y2="{YB}" stroke="#444" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{YB}" x2="{X0}" y2="{YT - 20}" stroke="#444" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{yb:.1f}" x2="{X1}" y2="{yb:.1f}" stroke="#444" stroke-width="2" stroke-dasharray="8 6"/>
<path d="{curve}" stroke="#444" stroke-width="3.5" stroke-linejoin="round"/>
</g>
<g font-family="Open Sans, sans-serif" font-size="14" fill="#444">
{''.join(f'<text x="{X((a + b) / 2):.1f}" y="{GROUND + 24}" text-anchor="middle" font-weight="600">{n}</text>' for n, a, b in phases)}
<text x="{X0 - 8}" y="{yb + 5:.1f}" text-anchor="end">BW</text>
<text x="{X0 - 8}" y="{YB + 5}" text-anchor="end">0</text>
<text x="{X0 - 8}" y="{YT - 18}" text-anchor="end">Force</text>
<text x="{X1 + 10}" y="{YB + 24}" text-anchor="end">Time</text>
<text x="{X(1.13):.1f}" y="{yb - 10:.1f}" text-anchor="middle">body weight</text>
<text x="{X(0.30):.1f}" y="{Y(0.62):.1f}" text-anchor="end">area below BW</text>
<text x="{X(0.30):.1f}" y="{Y(0.62) + 18:.1f}" text-anchor="end">(− impulse)</text>
<text x="{X(0.77):.1f}" y="{Y(1.55):.1f}" text-anchor="middle">area above BW</text>
<text x="{X(0.77):.1f}" y="{Y(1.55) + 18:.1f}" text-anchor="middle">(+ impulse)</text>
<text x="{X(t_off) + 6:.1f}" y="{YB - 8}">take-off</text>
</g>
</svg>
'''
open(OUT, 'w').write(svg)
print(OUT)
