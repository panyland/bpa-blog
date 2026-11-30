"""Tendon stress-strain figure for "Tendons, ligaments and cartilage".
Run from the repo root: python3 tools/fig_tendon.py  ->  posts/tendons-ligaments-and-cartilage/fig-1.svg
Left: full curve (toe, linear, microfailure, rupture). Right: loading/unloading loop with returned and lost energy.
Model: toe sigma = 3 e^2 (MPa, e in %) up to 2 %, then linear 12 MPa/% (E = 1.2 GPa)."""

DIR = 'posts/tendons-ligaments-and-cartilage'
ACC = '#6f9ccc'


def sigma(e):
    if e <= 2:
        return 3 * e * e
    if e <= 6:
        return 12 + 12 * (e - 2)
    if e <= 8.5:                       # microfailure: slope falls to zero at the peak
        s = (e - 6) / 2.5
        return 60 + 12 * 2.5 * (s - s * s / 2)
    if e <= 9.6:                       # rupture
        return 75 * (1 - (e - 8.5) / 1.1) ** 0.6
    return 0.0


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


DEFS = '''<defs>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#999" stroke-width="2"/></pattern>
</defs>'''

# ----- left panel -----
LX0, LX1, LY0, LY1 = 70, 390, 280, 50          # axes box: strain 0..10 %, stress 0..85 MPa
X = lambda e: LX0 + (LX1 - LX0) * e / 10
Y = lambda s: LY0 - (LY0 - LY1) * s / 85
es = [i / 50 for i in range(0, 481)]
curve = path([(X(e), Y(sigma(e))) for e in es if e <= 9.6])
regions = [(0, 2, 'toe'), (2, 6, 'linear'), (6, 8.5, 'micro-'), (8.5, 9.6, '')]
left = (f'<rect x="{X(0)}" y="{LY1}" width="{X(4) - X(0):.1f}" height="{LY0 - LY1}" fill="{ACC}" fill-opacity="0.12" stroke="none"/>'
        + ''.join(f'<line x1="{X(b):.1f}" y1="{LY1 + 10}" x2="{X(b):.1f}" y2="{LY0}" stroke="#bbb" stroke-width="1.5" stroke-dasharray="4 5"/>'
                  for b in (2, 6, 8.5))
        + f'<line x1="{LX0}" y1="{LY0}" x2="{LX1 + 12}" y2="{LY0}" stroke-width="2.5" marker-end="url(#ag)"/>'
        + f'<line x1="{LX0}" y1="{LY0}" x2="{LX0}" y2="{LY1 - 18}" stroke-width="2.5" marker-end="url(#ag)"/>'
        + f'<path d="{curve}" stroke-width="3.5"/>'
        # slope triangle in the linear region
        + f'<path d="M{X(3.5):.1f},{Y(sigma(3.5)):.1f} L{X(5):.1f},{Y(sigma(3.5)):.1f} L{X(5):.1f},{Y(sigma(5)):.1f}" stroke="{ACC}" stroke-width="2"/>')
ltext = (f'<text x="{(X(0) + X(2)) / 2:.0f}" y="{LY1 + 4}" text-anchor="middle">toe</text>'
         f'<text x="{(X(2) + X(6)) / 2:.0f}" y="{LY1 + 4}" text-anchor="middle">linear</text>'
         f'<text x="{(X(6) + X(8.5)) / 2:.0f}" y="{LY1 - 12}" text-anchor="middle">micro-</text>'
         f'<text x="{(X(6) + X(8.5)) / 2:.0f}" y="{LY1 + 4}" text-anchor="middle">failure</text>'
         f'<text x="{X(9.75):.0f}" y="{Y(22):.0f}">rupture</text>'
         f'<text x="{X(5) + 6:.0f}" y="{(Y(sigma(3.5)) + Y(sigma(5))) / 2 + 5:.0f}" fill="{ACC}" font-style="italic" font-size="16">E</text>'
         f'<text x="{X(2):.0f}" y="{LY1 + 26}" text-anchor="middle" fill="{ACC}" font-size="12">everyday and sport</text>'
         f'<text x="{LX0 - 10}" y="{LY1 - 16}" text-anchor="end">Stress</text>'
         f'<text x="{LX1 + 12}" y="{LY0 + 24}" text-anchor="end">Strain</text>'
         + ''.join(f'<text x="{X(v):.0f}" y="{LY0 + 20}" text-anchor="middle" font-size="12" fill="#888">{v} %</text>' for v in (2, 4, 6, 8)))

# ----- right panel: hysteresis loop up to 4 % -----
RX0, RX1, RY0, RY1 = 480, 700, 280, 50          # strain 0..4.5 %, stress 0..40 MPa
XR = lambda e: RX0 + (RX1 - RX0) * e / 4.5
YR = lambda s: RY0 - (RY0 - RY1) * s / 40
up = [(e, sigma(e)) for e in [i / 50 for i in range(0, 201)]]            # loading 0..4 %
# unloading curve: same end points, sits below; area between ~10 % of area under loading
down = [(e, sigma(e) * (e / 4) ** 0.35 if e > 0 else 0) for e, _ in up]
returned = path([(XR(e), YR(s)) for e, s in down] + [(XR(4), YR(0)), (XR(0), YR(0))]) + 'Z'
lost = path([(XR(e), YR(s)) for e, s in up] + [(XR(e), YR(s)) for e, s in reversed(down)]) + 'Z'
area = lambda pts: sum((pts[i + 1][0] - pts[i][0]) * (pts[i + 1][1] + pts[i][1]) / 2 for i in range(len(pts) - 1))
print(f'energy lost: {100 * (1 - area(down) / area(up)):.0f} %')
right = (f'<path d="{returned}" fill="{ACC}" fill-opacity="0.45" stroke="none"/>'
         f'<path d="{lost}" fill="#999" stroke="none"/>'
         f'<line x1="{RX0}" y1="{RY0}" x2="{RX1 + 12}" y2="{RY0}" stroke-width="2.5" marker-end="url(#ag)"/>'
         f'<line x1="{RX0}" y1="{RY0}" x2="{RX0}" y2="{RY1 - 18}" stroke-width="2.5" marker-end="url(#ag)"/>'
         f'<path d="{path([(XR(e), YR(s)) for e, s in up])}" stroke-width="3.5"/>'
         f'<path d="{path([(XR(e), YR(s)) for e, s in down])}" stroke-width="2.5" stroke-dasharray="7 5"/>')
rtext = (f'<text x="{XR(1.75):.0f}" y="{YR(17):.0f}" text-anchor="end">loading</text>'
         f'<text x="{XR(3.0):.0f}" y="{YR(5):.0f}" text-anchor="middle" font-size="13">returned ≈ 90 %</text>'
         f'<text x="{XR(1.6):.0f}" y="{YR(30):.0f}" text-anchor="middle" font-size="13">lost as heat ≈ 10 %</text>'
         f'<line x1="{XR(2.3):.0f}" y1="{YR(28.5):.0f}" x2="{XR(2.95):.0f}" y2="{YR(19):.0f}" stroke="#444" stroke-width="1.2"/>'
         f'<text x="{XR(4.1):.0f}" y="{YR(18):.0f}">unloading</text>'
         f'<text x="{RX0 - 10}" y="{RY1 - 16}" text-anchor="end">Stress</text>'
         f'<text x="{RX1 + 12}" y="{RY0 + 24}" text-anchor="end">Strain</text>')

W, H = 790, 320
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n{DEFS}\n'
       f'<rect width="{W}" height="{H}" fill="#fff"/>\n'
       f'<g fill="none" stroke="#444" stroke-linecap="round" stroke-linejoin="round">\n{left}\n{right}\n</g>\n'
       f'<g font-family="Open Sans, sans-serif" font-size="14" fill="#444">\n{ltext}\n{rtext}\n</g>\n</svg>\n')
open(f'{DIR}/fig-1.svg', 'w').write(svg)
print('done')
