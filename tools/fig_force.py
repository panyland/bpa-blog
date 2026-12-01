"""Force–length and force–velocity figures for 'How muscle length and speed affect force'.
Run from the repo root: python3 tools/fig_force.py
  -> posts/how-muscle-length-and-speed-affect-force/fig-1.svg  (force–length with sarcomere sketches)
  -> posts/how-muscle-length-and-speed-affect-force/fig-2.svg  (force–velocity and power)
Schematic human values: thick filament 1.65 µm, thin filament 1.27 µm, optimum 2.6–2.8 µm.
Force–velocity: Hill curve with a/F0 = 0.25 (concentric), eccentric plateau at 1.8 F0."""
import math

DIR = 'posts/how-muscle-length-and-speed-affect-force/'
ACC = '#c46f6f'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>')


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


# ---------------- Figure 1: force–length ----------------
THICK, THIN = 1.65, 1.27
FL = [(1.3, 0), (1.75, 0.75), (2.6, 1), (2.8, 1), (THICK + 2 * THIN, 0)]


def active(L):
    if L <= FL[0][0] or L >= FL[-1][0]:
        return 0.0
    for (x0, y0), (x1, y1) in zip(FL, FL[1:]):
        if x0 <= L <= x1:
            return y0 + (y1 - y0) * (L - x0) / (x1 - x0)


def passive(L):
    return max(0.0, 0.03 * (math.exp(2.5 * (L - 2.7)) - 1))


L0, L1 = 1.2, 4.4
X0, X1, YB, YT = 90, 650, 440, 220          # YT = force 1.0
X = lambda L: X0 + (X1 - X0) * (L - L0) / (L1 - L0)
Y = lambda f: YB - (YB - YT) * f


def sarcomere(cx, cy, L, s=50):
    """Small sarcomere sketch centred at (cx, cy); s = px per µm."""
    w = L * s
    zl, zr = cx - w / 2, cx + w / 2
    out = []
    for row in (-14, 14):
        y = cy + row
        out.append(f'<line x1="{zl:.1f}" y1="{y - 2}" x2="{zl + THIN * s:.1f}" y2="{y - 2}" stroke="#999" stroke-width="3"/>')
        out.append(f'<line x1="{zr:.1f}" y1="{y + 2}" x2="{zr - THIN * s:.1f}" y2="{y + 2}" stroke="#999" stroke-width="3"/>')
    tl, tr = cx - THICK * s / 2, cx + THICK * s / 2
    out.append(f'<line x1="{tl:.1f}" y1="{cy}" x2="{tr:.1f}" y2="{cy}" stroke="{G}" stroke-width="5"/>')
    x = tl + 5
    while x < cx - 5:
        out.append(f'<line x1="{x:.1f}" y1="{cy - 3}" x2="{x - 3:.1f}" y2="{cy - 7}" stroke="{G}" stroke-width="1.4"/>'
                   f'<line x1="{x:.1f}" y1="{cy + 3}" x2="{x - 3:.1f}" y2="{cy + 7}" stroke="{G}" stroke-width="1.4"/>')
        x += 7
    x = cx + 5
    while x < tr - 4:
        out.append(f'<line x1="{x:.1f}" y1="{cy - 3}" x2="{x + 3:.1f}" y2="{cy - 7}" stroke="{G}" stroke-width="1.4"/>'
                   f'<line x1="{x:.1f}" y1="{cy + 3}" x2="{x + 3:.1f}" y2="{cy + 7}" stroke="{G}" stroke-width="1.4"/>')
        x += 7
    for z in (zl, zr):
        out.append(f'<line x1="{z:.1f}" y1="{cy - 24}" x2="{z:.1f}" y2="{cy + 24}" stroke="{G}" stroke-width="3.5" stroke-linecap="round"/>')
    return ''.join(out)


Ls = [L0 + i * 0.005 for i in range(int((L1 - L0) / 0.005) + 1)]
act = path([(X(L), Y(active(L))) for L in Ls])
pas = path([(X(L), Y(passive(L))) for L in Ls if passive(L) < 1.05])
sketches = [(1.9, 'short'), (2.7, 'optimal'), (3.7, 'long')]
SY = 70
sk = []
for L, name in sketches:
    cx = X(L)
    sk.append(sarcomere(cx, SY, L))
    sk.append(f'<line x1="{cx:.1f}" y1="{SY + 36}" x2="{cx:.1f}" y2="{Y(active(L)) - 8:.1f}" stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 4"/>')
    sk.append(f'<circle cx="{cx:.1f}" cy="{Y(active(L)):.1f}" r="5.5" fill="{ACC}"/>')
    sk.append(f'<text x="{cx:.1f}" y="{SY - 30}" text-anchor="middle" font-weight="600">{name}</text>')

svg1 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 490" width="700" height="490">
<defs>{MARK}</defs>
<rect width="700" height="490" fill="#fff"/>
<g fill="none" stroke-linecap="round">
<line x1="{X0}" y1="{YB}" x2="{X1 + 12}" y2="{YB}" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{YB}" x2="{X0}" y2="{YT - 40}" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<path d="{pas}" stroke="{ACC}" stroke-width="3" stroke-dasharray="8 6"/>
<path d="{act}" stroke="{G}" stroke-width="3.5" stroke-linejoin="round"/>
</g>
<g {FONT} font-size="14" fill="{G}">
{''.join(sk)}
{''.join(f'<line x1="{X(L):.1f}" y1="{YB}" x2="{X(L):.1f}" y2="{YB + 6}" stroke="{G}" stroke-width="2"/><text x="{X(L):.1f}" y="{YB + 24}" text-anchor="middle">{L:.1f}</text>' for L in (1.5, 2.0, 2.5, 3.0, 3.5, 4.0))}
<text x="{X1 + 12}" y="{YB + 46}" text-anchor="end">Sarcomere length (µm)</text>
<text x="{X0 - 8}" y="{Y(1) + 5:.1f}" text-anchor="end">100%</text>
<text x="{X0 - 8}" y="{Y(0.5) + 5:.1f}" text-anchor="end">50%</text>
<text x="{X0 - 8}" y="{YB + 5}" text-anchor="end">0</text>
<text x="{X0 - 8}" y="{YT - 42}" text-anchor="end">Force</text>
<text x="{X(1.55):.1f}" y="{Y(0.62):.1f}" text-anchor="end" font-size="13">ascending limb</text>
<text x="{X(3.3):.1f}" y="{Y(0.84):.1f}" font-size="13">descending limb</text>
<text x="{X(2.25):.1f}" y="{Y(0.78):.1f}" font-weight="600">active</text>
<text x="{X(4.1) + 8:.1f}" y="{Y(0.55):.1f}" fill="{ACC}" font-weight="600">passive</text>
</g>
</svg>
'''
open(DIR + 'fig-1.svg', 'w').write(svg1)

# ---------------- Figure 2: force–velocity and power ----------------
A_HILL = 0.25
F_ECC_MAX, B_ECC = 1.8, 0.08


def force(v):
    """Normalised force (F/F0) at normalised velocity v/vmax; v > 0 shortening, v < 0 lengthening."""
    if v >= 0:
        return A_HILL * (1 - v) / (v + A_HILL)
    return F_ECC_MAX - (F_ECC_MAX - 1) * B_ECC / (B_ECC - v)


V0, V1 = -0.6, 1.08
X0, X1, YB, YT = 50, 650, 400, 80           # YT = force 1.8
X = lambda v: X0 + (X1 - X0) * (v - V0) / (V1 - V0)
Y = lambda f: YB - (YB - YT) * f / 1.8
vs = [V0 + i * 0.002 for i in range(int((1.0 - V0) / 0.002) + 1)]
fv = path([(X(v), Y(force(v))) for v in vs])
pw = [(v, v * force(v)) for v in vs if v >= 0]
v_pk, p_pk = max(pw, key=lambda t: t[1])
PSCALE = 0.75 / p_pk                         # draw peak power at 0.75 F0 height
pwr = path([(X(v), Y(p * PSCALE)) for v, p in pw])
print(f'peak power at v = {v_pk:.2f} vmax, F = {force(v_pk):.2f} F0')

svg2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 460" width="700" height="460">
<defs>{MARK}</defs>
<rect width="700" height="460" fill="#fff"/>
<rect x="{X0}" y="{YT - 30}" width="{X(0) - X0:.1f}" height="{YB - YT + 30}" fill="#f2f2f2"/>
<g fill="none" stroke-linecap="round">
<line x1="{X0}" y1="{YB}" x2="{X1 + 12}" y2="{YB}" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X(0):.1f}" y1="{YB}" x2="{X(0):.1f}" y2="{YT - 40}" stroke="{G}" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{Y(1):.1f}" x2="{X1}" y2="{Y(1):.1f}" stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 5"/>
<line x1="{X(v_pk):.1f}" y1="{Y(p_pk * PSCALE):.1f}" x2="{X(v_pk):.1f}" y2="{YB}" stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 5"/>
<path d="{pwr}" stroke="{ACC}" stroke-width="3" stroke-dasharray="8 6"/>
<path d="{fv}" stroke="{G}" stroke-width="3.5" stroke-linejoin="round"/>
<circle cx="{X(v_pk):.1f}" cy="{Y(p_pk * PSCALE):.1f}" r="5.5" fill="{ACC}" stroke="none"/>
<circle cx="{X(0):.1f}" cy="{Y(1):.1f}" r="5.5" fill="{G}" stroke="none"/>
</g>
<g {FONT} font-size="14" fill="{G}">
<text x="{(X0 + X(0)) / 2:.1f}" y="{YT - 8}" text-anchor="middle" font-weight="600">eccentric</text>
<text x="{(X0 + X(0)) / 2:.1f}" y="{YT + 10}" text-anchor="middle" font-size="13">(lengthening)</text>
<text x="{X(0.55):.1f}" y="{YT - 8}" text-anchor="middle" font-weight="600">concentric</text>
<text x="{X(0.55):.1f}" y="{YT + 10}" text-anchor="middle" font-size="13">(shortening)</text>
<text x="{X(0) + 10:.1f}" y="{Y(1) - 10:.1f}">isometric force F₀</text>
<text x="{X(-0.35):.1f}" y="{Y(force(-0.35)) + 28:.1f}" text-anchor="middle" font-weight="600">force</text>
<text x="{X(0.62):.1f}" y="{Y(0.68):.1f}" fill="{ACC}" font-weight="600">power</text>
<text x="{X(v_pk) + 10:.1f}" y="{Y(p_pk * PSCALE) - 12:.1f}" fill="{ACC}" font-size="13">peak power</text>
<line x1="{X(1):.1f}" y1="{YB}" x2="{X(1):.1f}" y2="{YB + 6}" stroke="{G}" stroke-width="2"/>
<text x="{X(1):.1f}" y="{YB + 24}" text-anchor="middle">v<tspan font-size="11" dy="3">max</tspan></text>
<line x1="{X(v_pk):.1f}" y1="{YB}" x2="{X(v_pk):.1f}" y2="{YB + 6}" stroke="{G}" stroke-width="2"/>
<text x="{X(v_pk):.1f}" y="{YB + 24}" text-anchor="middle">≈ ⅓ v<tspan font-size="11" dy="3">max</tspan></text>
<text x="{X(0):.1f}" y="{YB + 24}" text-anchor="middle">0</text>
<text x="{X1 + 12}" y="{YB + 48}" text-anchor="end">Shortening velocity</text>
<text x="{X0 + 6}" y="{YB + 48}">Lengthening velocity</text>
<text x="{X(0) - 8:.1f}" y="{YT - 42}" text-anchor="end">Force</text>
</g>
</svg>
'''
open(DIR + 'fig-2.svg', 'w').write(svg2)
print('done')
