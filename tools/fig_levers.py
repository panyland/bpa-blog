"""Elbow lever figures for "The skeleton as a system of levers".
Run from the repo root: python3 tools/fig_levers.py  ->  posts/the-skeleton-as-a-system-of-levers/fig-1.svg … fig-4.svg
Proportions: biceps moment arm 4 cm, hand 33 cm from the elbow (forearm drawn 33 cm = FA px)."""
import math

DIR = 'posts/the-skeleton-as-a-system-of-levers'
ACC = '#6f9ccc'
FA = 300                 # forearm length in px = 33 cm
INS = FA * 4 / 33        # biceps insertion distance in px = 4 cm

HEAD = f'''<defs>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>
<marker id="tick" viewBox="0 0 2 12" refX="1" refY="6" markerWidth="2" markerHeight="12" markerUnits="userSpaceOnUse"><path d="M1,0 L1,12" stroke="#444" stroke-width="2"/></marker>
</defs>'''


def svg(w, h, body, text):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{HEAD}\n'
            f'<rect width="{w}" height="{h}" fill="#fff"/>\n'
            f'<g fill="none" stroke="#444" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">\n{body}\n</g>\n'
            f'<g font-family="Open Sans, sans-serif" font-size="15" fill="#444">\n{text}\n</g>\n</svg>\n')


def dumbbell(x, y):
    return (f'<line x1="{x - 16}" y1="{y}" x2="{x + 16}" y2="{y}" stroke-width="5"/>'
            f'<rect x="{x - 26}" y="{y - 16}" width="10" height="32" rx="2" fill="#fff"/>'
            f'<rect x="{x + 16}" y="{y - 16}" width="10" height="32" rx="2" fill="#fff"/>')


# ---------- fig 1: torque and moment arms ----------
ex, ey = 170, 210                        # elbow
hx, hy = ex + FA, ey                     # hand
ix = ex + INS                            # biceps insertion
top = (ex + 6, 50)                       # biceps origin, near the shoulder
b1 = f'''<line x1="{ex}" y1="{ey}" x2="{ex}" y2="40"/>
<circle cx="{ex}" cy="34" r="8" fill="#fff"/>
<line x1="{ex}" y1="{ey}" x2="{hx}" y2="{hy}"/>
<line x1="{top[0]}" y1="{top[1]}" x2="{ix:.1f}" y2="{ey - 4}" stroke="{ACC}" stroke-width="9" stroke-opacity="0.45"/>
<line x1="{ix:.1f}" y1="{ey - 6}" x2="{ix - 6:.1f}" y2="{ey - 86}" stroke="{ACC}" stroke-width="5" marker-end="url(#aa)"/>
{dumbbell(hx, hy)}
<line x1="{hx}" y1="{hy + 20}" x2="{hx}" y2="{hy + 85}" marker-end="url(#ag)"/>
<circle cx="{ex}" cy="{ey}" r="9" fill="#fff"/>
<g stroke-width="2"><line x1="{ex}" y1="{ey + 34}" x2="{ix:.1f}" y2="{ey + 34}" marker-start="url(#tick)" marker-end="url(#tick)"/>
<line x1="{ex}" y1="{ey + 64}" x2="{hx}" y2="{ey + 64}" marker-start="url(#tick)" marker-end="url(#tick)"/></g>'''
t1 = f'''<text x="{ex - 16}" y="{ey + 5}" text-anchor="end">elbow</text>
<text x="{ex - 16}" y="40" text-anchor="end">shoulder</text>
<text x="{ex + 22}" y="110" fill="{ACC}" font-weight="600">biceps</text>
<text x="{ix + 6:.1f}" y="{ey - 70}" font-style="italic" font-size="17">F<tspan font-size="12" dy="4">m</tspan></text>
<text x="{hx + 12}" y="{hy + 80}" font-style="italic" font-size="17">W</text>
<text x="{ix + 8:.1f}" y="{ey + 39}">d<tspan font-size="11" dy="4">m</tspan><tspan dy="-4"> ≈ 4 cm</tspan></text>
<text x="{(ex + hx) / 2:.0f}" y="{ey + 58}" text-anchor="middle">d<tspan font-size="11" dy="4">W</tspan><tspan dy="-4"> ≈ 33 cm</tspan></text>
<text x="{(ex + hx) / 2 + 60:.0f}" y="80" text-anchor="middle" font-style="italic" font-size="16">F<tspan font-size="11" dy="4">m</tspan><tspan dy="-4"> · d</tspan><tspan font-size="11" dy="4">m</tspan><tspan dy="-4"> = W · d</tspan><tspan font-size="11" dy="4">W</tspan></text>'''
open(f'{DIR}/fig-2.svg', 'w').write(svg(560, 310, b1, t1))

# ---------- fig 2: force for speed ----------
ex, ey = 140, 250
ang = math.radians(40)
pt = lambda r, a: (ex + r * math.cos(a), ey - r * math.sin(a))
h0, h1 = pt(FA, 0), pt(FA, ang)
i0, i1 = pt(INS, 0), pt(INS, ang)
ri = INS + 16                             # insertion arc drawn just outside the bone ends
a_in0, a_in1 = pt(ri, 0.0), pt(ri, ang)
a_h0, a_h1 = pt(FA + 18, 0.02), pt(FA + 18, ang - 0.02)
b2 = f'''<line x1="{ex}" y1="{ey}" x2="{ex}" y2="40"/>
<line x1="{ex}" y1="{ey}" x2="{h0[0]:.1f}" y2="{h0[1]:.1f}" stroke="#bbb" stroke-dasharray="8 8"/>
<line x1="{ex}" y1="{ey}" x2="{h1[0]:.1f}" y2="{h1[1]:.1f}"/>
<line x1="{ex + 6}" y1="50" x2="{i1[0]:.1f}" y2="{i1[1]:.1f}" stroke="{ACC}" stroke-width="9" stroke-opacity="0.45"/>
<path d="M{a_h0[0]:.1f},{a_h0[1]:.1f} A{FA + 18},{FA + 18} 0 0 0 {a_h1[0]:.1f},{a_h1[1]:.1f}" stroke="{ACC}" stroke-width="4" marker-end="url(#aa)"/>
<path d="M{pt(INS, 0)[0]:.1f},{ey + 14} " stroke="none"/>
<circle cx="{i0[0]:.1f}" cy="{i0[1]:.1f}" r="4" fill="#bbb" stroke="#bbb"/>
<circle cx="{i1[0]:.1f}" cy="{i1[1]:.1f}" r="4" fill="{ACC}" stroke="{ACC}"/>
<circle cx="{h0[0]:.1f}" cy="{h0[1]:.1f}" r="5" fill="#bbb" stroke="#bbb"/>
<circle cx="{h1[0]:.1f}" cy="{h1[1]:.1f}" r="5" fill="{ACC}" stroke="{ACC}"/>
<circle cx="{ex}" cy="{ey}" r="9" fill="#fff"/>
<path d="M{ex + 30},{ey} A30,30 0 0 0 {pt(30, ang)[0]:.1f},{pt(30, ang)[1]:.1f}" stroke-width="2"/>'''
mid_h = pt(FA + 30, ang / 2)
t2 = f'''<text x="{ex - 16}" y="{ey + 5}" text-anchor="end">elbow</text>
<text x="{ex + 34}" y="{ey - 8}" font-style="italic" font-size="16">θ</text>
<text x="{i1[0] + 4:.1f}" y="{ey + 30}" text-anchor="middle">biceps attachment</text>
<text x="{i1[0] + 4:.1f}" y="{ey + 48}" text-anchor="middle">moves a little</text>
<text x="{mid_h[0] + 8:.1f}" y="{mid_h[1] - 4:.1f}">hand moves</text>
<text x="{mid_h[0] + 8:.1f}" y="{mid_h[1] + 14:.1f}">≈ 8× as far</text>
<text x="{mid_h[0] + 8:.1f}" y="{mid_h[1] + 32:.1f}">in the same time</text>
<text x="{(ex + h0[0]) / 2:.0f}" y="{ey + 30}" text-anchor="middle" font-style="italic" font-size="17">v = ωr</text>'''
open(f'{DIR}/fig-3.svg', 'w').write(svg(600, 310, b2, t2))
# ---------- fig 3: ankle as a second-class lever (calf raise) ----------
CM = 13                                   # px per cm
ax_, gy = 440, 250                        # axis: ball of the foot, on the ground
heel = (ax_ - 20 * CM, 205)               # Achilles line ~20 cm from the axis
ank = (ax_ - 15 * CM, 216)                # ankle (body weight line) ~15 cm from the axis
b3 = f'''<line x1="60" y1="{gy}" x2="560" y2="{gy}" stroke="#ccc" stroke-width="2"/>
<line x1="{heel[0]}" y1="{heel[1]}" x2="{ax_}" y2="{gy - 8}"/>
<line x1="{ax_}" y1="{gy - 8}" x2="{ax_ + 55}" y2="{gy - 6}"/>
<line x1="{ank[0]}" y1="{ank[1]}" x2="{ank[0] - 18}" y2="40"/>
<line x1="{heel[0] + 2}" y1="{heel[1] - 4}" x2="{heel[0] + 22}" y2="58" stroke="{ACC}" stroke-width="9" stroke-opacity="0.45"/>
<line x1="{heel[0] + 2}" y1="{heel[1] - 6}" x2="{heel[0] + 12}" y2="{heel[1] - 92}" stroke="{ACC}" stroke-width="5" marker-end="url(#aa)"/>
<line x1="{ank[0] + 20}" y1="70" x2="{ank[0] + 20}" y2="{ank[1] - 14}" marker-end="url(#ag)"/>
<circle cx="{ank[0]}" cy="{ank[1]}" r="6" fill="#fff"/>
<circle cx="{ax_}" cy="{gy - 8}" r="9" fill="#fff"/>
<g stroke-width="2" stroke-dasharray="3 5" stroke="#999"><line x1="{heel[0]}" y1="{heel[1] + 6}" x2="{heel[0]}" y2="{gy + 30}"/><line x1="{ank[0]}" y1="{ank[1] + 6}" x2="{ank[0]}" y2="{gy + 58}"/><line x1="{ax_}" y1="{gy + 4}" x2="{ax_}" y2="{gy + 58}"/></g>
<g stroke-width="2"><line x1="{heel[0]}" y1="{gy + 30}" x2="{ax_}" y2="{gy + 30}" marker-start="url(#tick)" marker-end="url(#tick)"/>
<line x1="{ank[0]}" y1="{gy + 58}" x2="{ax_}" y2="{gy + 58}" marker-start="url(#tick)" marker-end="url(#tick)"/></g>'''
t3 = f'''<text x="{heel[0] - 10}" y="62" text-anchor="end" fill="{ACC}" font-weight="600">calf muscles</text>
<text x="{heel[0] - 10}" y="80" text-anchor="end" fill="{ACC}" font-weight="600">+ Achilles tendon</text>
<text x="{heel[0] - 10}" y="{heel[1] - 50}" text-anchor="end" font-style="italic" font-size="17">F<tspan font-size="12" dy="4">A</tspan></text>
<text x="{ank[0] + 30}" y="{ank[1] - 52}">(body weight)</text>
<text x="{ank[0] + 30}" y="{ank[1] - 72}" font-style="italic" font-size="17">W</text>
<text x="{ank[0] - 12}" y="{ank[1] + 26}" text-anchor="end">ankle</text>
<text x="{ax_}" y="{gy - 26}" text-anchor="middle">axis</text>
<text x="{ax_ + 20}" y="{gy + 22}">ball of the foot</text>
<text x="{(heel[0] + ax_) / 2:.0f}" y="{gy + 24}" text-anchor="middle">d<tspan font-size="11" dy="4">A</tspan><tspan dy="-4"> ≈ 20 cm</tspan></text>
<text x="{(ank[0] + ax_) / 2:.0f}" y="{gy + 52}" text-anchor="middle">d<tspan font-size="11" dy="4">W</tspan><tspan dy="-4"> ≈ 15 cm</tspan></text>
<text x="470" y="90" text-anchor="middle" font-style="italic" font-size="16">MA = d<tspan font-size="11" dy="4">A</tspan><tspan dy="-4"> / d</tspan><tspan font-size="11" dy="4">W</tspan><tspan dy="-4"> &gt; 1</tspan></text>
<text x="470" y="114" text-anchor="middle" font-size="13" fill="#888">(biceps at the elbow: MA ≈ 0.12)</text>'''
open(f'{DIR}/fig-4.svg', 'w').write(svg(600, 330, b3, t3))
# ---------- fig 1: moment of inertia, straight vs folded leg ----------
def leg(hip, pts):
    # pts: hip, knee, ankle, toe; returns body, mass-element dots along thigh and shank
    body = '<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>'
    dots = []
    for (x0, y0), (x1, y1) in zip(pts[:2], pts[1:3]):
        for k in range(1, 6):
            s = k / 5
            dots.append((x0 + s * (x1 - x0), y0 + s * (y1 - y0)))
    dots.append(pts[2])
    return body, dots

def panel(hip, pts, label, sub):
    body, dots = leg(hip, pts)
    far = dots[-1]
    d = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{ACC}" stroke="none"/>' for x, y in dots[:-1])
    d += f'<circle cx="{far[0]:.1f}" cy="{far[1]:.1f}" r="7" fill="{ACC}" stroke="none"/>'
    dx, dy = far[0] - hip[0], far[1] - hip[1]
    n = math.hypot(dx, dy)
    ox, oy = -dy / n * 20, dx / n * 20            # offset to one side of the leg
    rline = (f'<line x1="{hip[0] + ox:.1f}" y1="{hip[1] + oy:.1f}" x2="{far[0] + ox:.1f}" y2="{far[1] + oy:.1f}" '
             f'stroke="#999" stroke-width="2" marker-start="url(#tick)" marker-end="url(#tick)"/>')
    rlab = (f'<text x="{(hip[0] + far[0]) / 2 + 2.2 * ox:.1f}" y="{(hip[1] + far[1]) / 2 + 2.2 * oy + 5:.1f}" '
            f'text-anchor="middle" fill="#888" font-style="italic" font-size="16">r</text>')
    return (rline + body + d + f'<circle cx="{hip[0]}" cy="{hip[1]}" r="9" fill="#fff"/>',
            rlab + f'<text x="{hip[0]}" y="300" text-anchor="middle" font-weight="600">{label}</text>'
            f'<text x="{hip[0]}" y="318" text-anchor="middle" fill="#888" font-size="13">{sub}</text>', far)

hipA, hipB = (150, 50), (430, 50)
A = [hipA, (150, 150), (150, 250), (172, 254)]
B = [hipB, (472, 141), (378, 118), (362, 134)]
bA, tA, farA = panel(hipA, A, 'straight leg', 'mass far from the hip: large I')
bB, tB, farB = panel(hipB, B, 'folded leg', 'mass close to the hip: small I')
b0 = bA + bB
t0 = (tA + tB +
      f'<text x="{hipA[0] + 16}" y="{hipA[1] + 5}">hip</text>'
      f'<text x="{hipB[0] + 16}" y="{hipB[1] + 5}">hip</text>'
      f'<text x="{farA[0] + 14:.1f}" y="{farA[1] - 10:.1f}" fill="{ACC}" font-style="italic" font-size="16">dm</text>'
      f'<text x="{farB[0] + 6:.1f}" y="{farB[1] + 30:.1f}" fill="{ACC}" font-style="italic" font-size="16">dm</text>'
      f'<text x="290" y="200" text-anchor="middle" font-style="italic" font-size="19">I = ∫ r<tspan font-size="12" dy="-7">2</tspan><tspan dy="7"> dm</tspan></text>')
open(f'{DIR}/fig-1.svg', 'w').write(svg(580, 330, b0, t0))
print('done')
