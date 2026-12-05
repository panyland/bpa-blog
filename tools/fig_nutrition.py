"""Figures for Part 8 nutrition posts.
Run from the repo root: python3 tools/fig_nutrition.py
  -> energy-and-macronutrient-needs-of-athletes/fig-1.svg  Energy availability of the example runner (FFM 67.5 kg,
                one-hour run 890 kcal): intake 3900 kcal -> EA 44.6, intake 2900 kcal -> EA 29.8 kcal/kg FFM/day
  -> protein-and-muscle-protein-synthesis/fig-1.svg  Schematic MPS and MPB over a day: meals at 7.5, 12, 17, 20.5 h,
                training 15.5-16.5 h. MPS = 1 + meal responses (amplitude 1.0, x1.6 after training, decaying over 24 h)
                + 0.3 after training; MPB = 1.15 - 0.12 per meal response + 0.25 after training (decay 3 h)
  -> exercise-in-heat-and-cold/fig-1.svg  Heat balance of a runner (schematic arrows, gains grey, losses accent)
  -> exercise-in-heat-and-cold/fig-2.svg  Schematic 60-min run at constant speed, cool (18 C) vs hot (32 C):
                Tc = 37.2 + A(1 - exp(-t/12)) + k t  (cool A 1.3, k 0.002; hot A 1.6, k 0.017)
                HR = 70 + (base - 70)(1 - exp(-t/1.5)) + d t  (cool base 150, d 0.1; hot base 154, d 0.3)
  -> altitude-physiology-and-training/fig-1.svg  vs altitude 0-5000 m: inspired PO2 from the standard atmosphere,
                arterial saturation (acute, unacclimatised) and VO2max (100 % to 1000 m, then -6.3 % per 1000 m)
  -> altitude-physiology-and-training/fig-2.svg  Acclimatisation timeline over 28 days at 2500 m (schematic, relative
                to sea level): ventilation, plasma volume, red cell mass, haemoglobin concentration"""

DIR = 'posts/energy-and-macronutrient-needs-of-athletes/'
DIR2 = 'posts/protein-and-muscle-protein-synthesis/'
DIR3 = 'posts/exercise-in-heat-and-cold/'
DIR4 = 'posts/altitude-physiology-and-training/'
import math
ACC = '#a8923c'
ACCL = '#f1ead0'
ACCT = '#86742c'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
FFM = 67.5
EX = 890


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def write(d, name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(d + name, 'w').write(svg)
    print(d + name)


def fig1():
    o = []
    X0, X1 = 150, 560
    X = lambda e: X0 + e / 4000 * (X1 - X0)
    rows = (('adequate', 3900), ('low', 2900))
    top, h, gap = 60, 62, 46
    for k, (name, intake) in enumerate(rows):
        y = top + k * (h + gap)
        avail = intake - EX
        ea = avail / FFM
        o.append(txt(X0 - 14, y + h / 2 - 4, name, 14, G, 'end', 700))
        o.append(txt(X0 - 14, y + h / 2 + 13, f'intake {intake} kcal', 12, G, 'end'))
        o.append(f'<rect x="{X(0):.1f}" y="{y}" width="{X(EX) - X(0):.1f}" height="{h}" fill="#d6d6d6"/>')
        o.append(f'<rect x="{X(EX):.1f}" y="{y}" width="{X(intake) - X(EX):.1f}" height="{h}" fill="{ACCL}"/>')
        o.append(f'<rect x="{X(0):.1f}" y="{y}" width="{X(intake) - X(0):.1f}" height="{h}" fill="none" stroke="{G}" stroke-width="1.6"/>')
        o.append(line(X(EX), y, X(EX), y + h, G, 1.6))
        o.append(txt((X(0) + X(EX)) / 2, y + h / 2 - 3, 'exercise', 12, G, 'middle', 700))
        o.append(txt((X(0) + X(EX)) / 2, y + h / 2 + 13, f'{EX} kcal', 12, G, 'middle'))
        o.append(txt((X(EX) + X(intake)) / 2, y + h / 2 - 3, 'available for the body', 12, ACCT, 'middle', 700))
        o.append(txt((X(EX) + X(intake)) / 2, y + h / 2 + 13, f'{avail} kcal', 12, ACCT, 'middle', 700))
        o.append(txt(X(intake) + 14, y + h / 2 - 3, f'{avail} / {FFM:g} kg', 12, G, 'start'))
        o.append(txt(X(intake) + 14, y + h / 2 + 15, f'EA ≈ {ea:.0f}', 14, ACCT, 'start', 700))
    yb = top + 2 * (h + gap) - gap + 14
    o.append(line(X0, yb, X1, yb, G, 1.4))
    for e in range(0, 4001, 1000):
        o.append(line(X(e), yb, X(e), yb + 5, G, 1.4))
        o.append(txt(X(e), yb + 21, str(e), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, yb + 42, 'energy per day (kcal)', 12, G, 'middle', 700))
    o.append(txt(X(0), 36, 'energy availability (EA) in kcal per kg fat-free mass per day', 12, G, 'start'))
    write(DIR, 'fig-1.svg', 700, yb + 56, '\n'.join(o) + '\n')


MEALS = (7.5, 12, 17, 20.5)
EX0, EX1 = 15.5, 16.5


def meal(t, tm):
    d = t - tm
    if d <= 0 or d >= 3.2:
        return 0.0
    return math.sin(math.pi * d / 3.2) ** 2


def sens(t):
    return 1 + (0.6 * math.exp(-(t - EX1) / 24) if t > EX1 else 0.0)


def mps(t):
    v = 1.0 + sum(meal(t, m) * sens(m) for m in MEALS)
    if t > EX1:
        d = t - EX1
        v += 0.35 * (1 - math.exp(-d / 0.7)) * math.exp(-d / 8)
    return v


def mpb(t):
    v = 1.15 - 0.12 * sum(meal(t, m) for m in MEALS)
    if t > EX0:
        v += 0.25 * math.exp(-(t - EX1) / 3) if t > EX1 else 0.25 * (t - EX0) / (EX1 - EX0)
    return v


def protein_fig1():
    o = []
    X0, X1, top, bot = 80, 670, 50, 300
    X = lambda t: X0 + t / 24 * (X1 - X0)
    Y = lambda v: bot - v / 2.9 * (bot - top)
    ts = [i * 24 / 1200 for i in range(1201)]
    # net balance shading between curves
    for i in range(len(ts) - 1):
        t0, t1 = ts[i], ts[i + 1]
        a0, b0, a1, b1 = mps(t0), mpb(t0), mps(t1), mpb(t1)
        col = ACCL if (a0 + a1) > (b0 + b1) else '#e4e4e4'
        o.append(f'<path d="M{X(t0):.1f},{Y(a0):.1f} L{X(t1):.1f},{Y(a1):.1f} L{X(t1):.1f},{Y(b1):.1f} L{X(t0):.1f},{Y(b0):.1f} z" fill="{col}" stroke="{col}" stroke-width="0.6"/>')
    o.append(f'<rect x="{X(EX0):.1f}" y="{top}" width="{X(EX1) - X(EX0):.1f}" height="{bot - top}" fill="none"/>')
    o.append(f'<path d="M' + ' L'.join(f'{X(t):.1f},{Y(mpb(t)):.1f}' for t in ts) + f'" fill="none" stroke="#888" stroke-width="2.2" stroke-dasharray="6 4"/>')
    o.append(f'<path d="M' + ' L'.join(f'{X(t):.1f},{Y(mps(t)):.1f}' for t in ts) + f'" fill="none" stroke="{ACC}" stroke-width="2.6"/>')
    # meals and training markers
    for m in MEALS:
        o.append(f'<path d="M{X(m):.1f},{bot + 4} l-6,11 h12 z" fill="{G}"/>')
    o.append(txt(X(MEALS[0]), bot + 30, 'meal', 11, G, 'middle', 700))
    o.append(f'<rect x="{X(EX0):.1f}" y="{bot + 4}" width="{X(EX1) - X(EX0):.1f}" height="11" fill="{ACC}"/>')
    o.append(txt(X((EX0 + EX1) / 2) - 8, bot + 30, 'training', 11, ACCT, 'end', 700))
    # labels
    o.append(txt(X(1), Y(mpb(1)) - 10, 'breakdown', 13, '#777', 'start', 700))
    o.append(txt(X(1), Y(mps(1)) + 22, 'synthesis', 13, ACCT, 'start', 700))
    o.append(txt(X(18.6), Y(1.75), 'net', 12, ACCT, 'middle', 700))
    o.append(txt(X(18.6), Y(1.75) + 15, 'positive', 12, ACCT, 'middle', 700))
    o.append(txt(X(10.5), Y(0.75), 'net negative', 12, '#777', 'middle', 700))
    o.append(line(X(10.5), Y(0.75) - 13, X(10.5), Y(1.0) + 2, '#777', 1.2))
    # axes
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(line(X0, top, X0, bot, G, 1.6))
    for h in range(0, 25, 4):
        o.append(line(X(h), bot, X(h), bot + 4, G, 1.4))
        o.append(txt(X(h), bot + 48, f'{h:02d}:00', 11, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 68, 'time of day', 12, G, 'middle', 700))
    o.append(txt(X0 - 16, (top + bot) / 2, 'rate (relative)', 12, G, 'middle', 700, rot=-90))
    write(DIR2, 'fig-1.svg', 700, bot + 80, '\n'.join(o) + '\n')


def marker_defs():
    return ('<defs>\n'
            f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>\n'
            f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>\n'
            '</defs>')


def arrow(x1, y1, x2, y2, col, mk, w=4, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" marker-end="url(#{mk})"{d}/>')


def wavy(x1, y1, x2, y2, col, mk, w=3, n=5, amp=6):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    pts = []
    for i in range(121):
        f = i / 120
        a = amp * math.sin(f * n * 2 * math.pi) * (1 if f < 0.85 else (1 - f) / 0.15)
        pts.append(f'{x1 + dx * f + nx * a:.1f},{y1 + dy * f + ny * a:.1f}')
    return (f'<path d="M' + ' L'.join(pts) + f'" fill="none" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" marker-end="url(#{mk})"/>')


def heat_fig1():
    o = [marker_defs()]
    # runner facing right
    o.append(f'<g fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">')
    o.append('<circle cx="318" cy="100" r="15" fill="#fff"/>')
    o.append('<path d="M312,118 L298,190"/>')
    o.append('<path d="M310,128 L332,152 L350,138"/>')
    o.append('<path d="M310,128 L290,152 L274,144"/>')
    o.append('<path d="M298,190 L330,222 L322,266"/>')
    o.append('<path d="M298,190 L278,228 L248,244"/>')
    o.append('</g>')
    o.append(line(150, 270, 470, 270, G, 1.6))
    # metabolic heat (inside the body)
    o.append(f'<circle cx="304" cy="160" r="30" fill="{ACCL}" fill-opacity="0.75" stroke="none"/>')
    o.append(txt(232, 196, 'heat from the', 13, G, 'end', 700))
    o.append(txt(232, 212, 'muscles (M − W)', 13, G, 'end', 700))
    o.append(line(236, 198, 280, 176, G, 1.3))
    # sun and radiation in
    o.append(f'<circle cx="88" cy="62" r="20" fill="none" stroke="{G}" stroke-width="3"/>')
    for k in range(8):
        a = k * math.pi / 4
        o.append(line(88 + 27 * math.cos(a), 62 + 27 * math.sin(a), 88 + 37 * math.cos(a), 62 + 37 * math.sin(a), G, 3))
    o.append(wavy(126, 70, 294, 100, G, 'ag'))
    o.append(txt(150, 50, '<tspan font-weight="700">radiation</tspan> from the sun', 13, G, 'start'))
    # evaporation of sweat
    for x0, y0 in ((334, 84), (344, 112)):
        o.append(arrow(x0, y0, x0 + 46, y0 - 48, ACC, 'aa', 4))
    for cx, cy in ((330, 132), (322, 146), (340, 120)):
        o.append(f'<path d="M{cx},{cy - 6} q4,6 0,9 q-4,-3 0,-9 z" fill="{ACC}"/>')
    o.append(txt(392, 38, 'evaporation', 13, ACCT, 'start', 700))
    o.append(txt(392, 54, 'of sweat', 13, ACCT, 'start'))
    # air flow and convection
    for y in (150, 175, 200):
        o.append(arrow(520, y, 380, y, '#999', 'ag', 2, '7 6'))
    o.append(txt(528, 172, 'air flow', 13, G, 'start', 700))
    o.append(txt(528, 188, '(running speed', 13, G, 'start'))
    o.append(txt(528, 204, '+ wind)', 13, G, 'start'))
    o.append(arrow(284, 146, 214, 126, ACC, 'aa', 4))
    o.append(arrow(282, 172, 210, 162, ACC, 'aa', 4))
    o.append(txt(200, 150, 'convection', 13, ACCT, 'end', 700))
    # conduction to the ground
    o.append(arrow(330, 268, 344, 296, ACC, 'aa', 3))
    o.append(txt(352, 300, 'conduction (small)', 13, ACCT, 'start', 700))
    # legend
    o.append(line(80, 330, 110, 330, G, 4))
    o.append(txt(118, 335, 'heat gain', 13, G))
    o.append(line(220, 330, 250, 330, ACC, 4))
    o.append(txt(258, 335, 'heat loss', 13, ACCT))
    write(DIR3, 'fig-1.svg', 700, 350, '\n'.join(o) + '\n')


def tc(t, hot):
    A, k = (1.6, 0.017) if hot else (1.3, 0.002)
    return 37.2 + A * (1 - math.exp(-t / 12)) + k * t


def hr(t, hot):
    b, d = (154, 0.3) if hot else (150, 0.1)
    return 70 + (b - 70) * (1 - math.exp(-t / 1.5)) + d * t


def heat_fig2():
    o = []
    X0, X1 = 90, 560
    X = lambda t: X0 + t / 60 * (X1 - X0)
    ts = [i * 60 / 600 for i in range(601)]
    panels = ((40, 190, 37.0, 40.0, tc, 'core temperature (°C)', (37, 38, 39, 40), '{:.0f}'),
              (250, 400, 60, 180, hr, 'heart rate (bpm)', (60, 90, 120, 150, 180), '{:.0f}'))
    for top, bot, lo, hi, f, lab, ticks, fmt in panels:
        Y = lambda v, top=top, bot=bot, lo=lo, hi=hi: bot - (v - lo) / (hi - lo) * (bot - top)
        o.append(line(X0, bot, X1, bot, G, 1.6))
        o.append(line(X0, top, X0, bot, G, 1.6))
        for v in ticks:
            o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.4))
            o.append(txt(X0 - 9, Y(v) + 4, fmt.format(v), 12, G, 'end'))
        o.append(txt(X0 - 46, (top + bot) / 2, lab, 12, G, 'middle', 700, rot=-90))
        o.append(f'<path d="M' + ' L'.join(f'{X(t):.1f},{Y(f(t, False)):.1f}' for t in ts) + f'" fill="none" stroke="#888" stroke-width="2.4" stroke-dasharray="7 5"/>')
        o.append(f'<path d="M' + ' L'.join(f'{X(t):.1f},{Y(f(t, True)):.1f}' for t in ts) + f'" fill="none" stroke="{ACC}" stroke-width="2.8"/>')
        o.append(txt(X1 + 8, Y(f(60, True)) + 4, 'hot (32 °C)', 12, ACCT, 'start', 700))
        o.append(txt(X1 + 8, Y(f(60, False)) + 4, 'cool (18 °C)', 12, '#777', 'start', 700))
        if f is hr:
            o.append(txt(X(36), Y(hr(36, True)) - 16, 'cardiovascular drift', 12, ACCT, 'middle', 700))
    for t in range(0, 61, 10):
        o.append(line(X(t), 400, X(t), 405, G, 1.4))
        o.append(txt(X(t), 421, str(t), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, 442, 'time (min)', 12, G, 'middle', 700))
    write(DIR3, 'fig-2.svg', 700, 456, '\n'.join(o) + '\n')


def pb(h):
    """Barometric pressure (mmHg) at altitude h (m), standard atmosphere."""
    return 760 * (1 - 2.25577e-5 * h) ** 5.25588


def pio2(h):
    return (pb(h) - 47) * 0.2093


def sao2(h):
    """Arterial saturation (%), acute exposure at rest, schematic."""
    return 98.0 - 0.9 * (h / 1000) ** 2.1


def vo2max(h):
    return 100.0 if h <= 1000 else 100.0 - 6.3 * (h - 1000) / 1000


def alt_fig1():
    o = []
    X0, X1, top, bot = 90, 560, 50, 330
    X = lambda h: X0 + h / 5000 * (X1 - X0)
    hs = [i * 5000 / 500 for i in range(501)]
    # left axis: percentage (saturation, VO2max); right axis: PiO2
    Y = lambda v: bot - (v - 60) / 45 * (bot - top)
    YP = lambda p: bot - (p - 60) / 100 * (bot - top)
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(line(X0, top, X0, bot, G, 1.6))
    o.append(line(X1, top, X1, bot, G, 1.6))
    for v in (60, 70, 80, 90, 100):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.4))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    for p in (60, 80, 100, 120, 140, 160):
        o.append(line(X1, YP(p), X1 + 5, YP(p), ACCT, 1.4))
        o.append(txt(X1 + 9, YP(p) + 4, str(p), 12, ACCT, 'start'))
    o.append(txt(X0 - 44, (top + bot) / 2, 'percent of sea level', 12, G, 'middle', 700, rot=-90))
    o.append(txt(X1 + 52, (top + bot) / 2, 'inspired PO₂ (mmHg)', 12, ACCT, 'middle', 700, rot=-90))
    o.append(f'<path d="M' + ' L'.join(f'{X(h):.1f},{YP(pio2(h)):.1f}' for h in hs) + f'" fill="none" stroke="{ACC}" stroke-width="2.8"/>')
    o.append(f'<path d="M' + ' L'.join(f'{X(h):.1f},{Y(sao2(h)):.1f}' for h in hs) + f'" fill="none" stroke="{G}" stroke-width="2.4"/>')
    o.append(f'<path d="M' + ' L'.join(f'{X(h):.1f},{Y(vo2max(h)):.1f}' for h in hs) + f'" fill="none" stroke="#888" stroke-width="2.4" stroke-dasharray="7 5"/>')
    o.append(txt(X(3150), YP(pio2(3150)) - 12, 'inspired PO₂', 12, ACCT, 'middle', 700))
    o.append(txt(X(2650), Y(sao2(2650)) + 20, 'arterial saturation', 12, G, 'middle', 700).replace('<text ', '<text stroke="#fff" stroke-width="4" paint-order="stroke" '))
    o.append(txt(X(620), Y(100) - 12, 'VO₂max', 12, '#777', 'middle', 700))
    for h in range(0, 5001, 1000):
        o.append(line(X(h), bot, X(h), bot + 5, G, 1.4))
        o.append(txt(X(h), bot + 21, str(h), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 42, 'altitude (m)', 12, G, 'middle', 700))
    write(DIR4, 'fig-1.svg', 700, bot + 56, '\n'.join(o) + '\n')


def alt_curves(t):
    """Relative change (%) vs sea level at day t of a stay at 2500 m. Schematic."""
    ve = 38 * (1 - math.exp(-t / 2.2))
    pv = -11 * (1 - math.exp(-t / 1.6)) + 3.0 * (1 - math.exp(-t / 14))
    rcm = 7.0 * max(0.0, 1 - math.exp(-(max(t - 4, 0)) / 13))
    hb = (1 + rcm / 100) / (1 + 0.55 * pv / 100 + 0.45 * rcm / 100) * 100 - 100
    return ve, pv, rcm, hb


def alt_fig2():
    o = []
    X0, X1, top, bot = 95, 470, 45, 300
    X = lambda t: X0 + t / 28 * (X1 - X0)
    Y = lambda v: bot - (v + 15) / 60 * (bot - top)
    ts = [i * 28 / 560 for i in range(561)]
    o.append(line(X0, Y(0), X1, Y(0), G, 1.4, ' stroke-dasharray="4 4"'))
    o.append(line(X0, top, X0, bot, G, 1.6))
    for v in (-10, 0, 10, 20, 30, 40):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.4))
        o.append(txt(X0 - 9, Y(v) + 4, f'{v:+d}' if v else '0', 12, G, 'end'))
    o.append(txt(X0 - 46, (top + bot) / 2, 'change from sea level (%)', 12, G, 'middle', 700, rot=-90))
    series = ((0, 'ventilation', ACC, 2.8, '', 0), (3, 'haemoglobin concentration', G, 2.4, '', -8),
              (2, 'red cell mass', '#888', 2.4, ' stroke-dasharray="7 5"', 12),
              (1, 'plasma volume', '#888', 2.2, ' stroke-dasharray="2 4"', 4))
    for i, lab, col, w, dash, dy in series:
        o.append(f'<path d="M' + ' L'.join(f'{X(t):.1f},{Y(alt_curves(t)[i]):.1f}' for t in ts) + f'" fill="none" stroke="{col}" stroke-width="{w}"{dash}/>')
        o.append(txt(X1 + 8, Y(alt_curves(28)[i]) + 4 + dy, lab, 12, ACCT if col == ACC else ('#777' if col == '#888' else G), 'start', 700))
    for t in range(0, 29, 7):
        o.append(line(X(t), bot, X(t), bot + 5, G, 1.4))
        o.append(txt(X(t), bot + 21, str(t), 12, G, 'middle'))
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(txt((X0 + X1) / 2, bot + 42, 'days at 2500 m', 12, G, 'middle', 700))
    write(DIR4, 'fig-2.svg', 700, bot + 56, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    protein_fig1()
    heat_fig1()
    heat_fig2()
    alt_fig1()
    alt_fig2()
