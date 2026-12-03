"""Figures for 'Measuring fuel use from rest to exercise'.
Run from the repo root: python3 tools/fig_fuel.py
  -> posts/measuring-fuel-use-from-rest-to-exercise/fig-1.svg  (share of energy from carbohydrate and fat vs RER,
     from the non-protein RQ table; zone above 1.0 where the mix cannot be read)
  -> posts/measuring-fuel-use-from-rest-to-exercise/fig-2.svg  (crossover: share of carbohydrate and fat vs intensity,
     and energy rate from each fuel with the Fatmax peak; schematic logistic model)
  -> posts/measuring-fuel-use-from-rest-to-exercise/fig-3.svg  (oxygen uptake before, during and after exercise:
     oxygen deficit, steady state, EPOC fast and slow components; schematic exponentials)"""
import math

DIR = 'posts/measuring-fuel-use-from-rest-to-exercise/'
ACC = '#c08a45'
ACCL = '#f1dcbc'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>')
HATCH = (f'<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<line x1="0" y1="0" x2="0" y2="7" stroke="#bbb" stroke-width="2"/></pattern>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, italic=False):
    w = f' font-weight="{weight}"' if weight else ''
    i = ' font-style="italic"' if italic else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{i}>{s}</text>'


def ylabel(x, y, s):
    return f'<text transform="translate({x},{y}) rotate(-90)" text-anchor="middle" {FONT} font-size="13" fill="{G}">{s}</text>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}{HATCH}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


# non-protein RQ table: RER -> % of energy from carbohydrate
RQ = [(0.707, 0), (0.75, 15.6), (0.80, 33.4), (0.85, 50.7), (0.90, 67.5), (0.95, 84.0), (1.00, 100)]


def fig1():
    o = []
    X0, X1, Y0, Y1 = 80, 660, 340, 50
    r0, r1 = 0.70, 1.15
    X = lambda r: X0 + (r - r0) / (r1 - r0) * (X1 - X0)
    Y = lambda p: Y0 - p / 100 * (Y0 - Y1)
    curve = [(X(0.70), Y(0))] + [(X(r), Y(p)) for r, p in RQ]
    o.append(f'<path d="{path(curve)} L{X(1.0):.1f},{Y0} L{X0},{Y0} z" fill="{ACC}"/>')
    o.append(f'<path d="{path(curve)} L{X(1.0):.1f},{Y1} L{X0},{Y1} z" fill="{ACCL}"/>')
    o.append(f'<path d="{path(curve)}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    # zone above 1.0
    o.append(f'<rect x="{X(1.0):.1f}" y="{Y1}" width="{X(r1) - X(1.0):.1f}" height="{Y0 - Y1}" fill="url(#hatch)"/>')
    o.append(txt((X(1.0) + X(r1)) / 2, Y(62), 'Above 1.0:', 12, G, 'middle', 600))
    o.append(txt((X(1.0) + X(r1)) / 2, Y(62) + 16, 'extra CO₂ from', 12, G, 'middle'))
    o.append(txt((X(1.0) + X(r1)) / 2, Y(62) + 31, 'buffering or', 12, G, 'middle'))
    o.append(txt((X(1.0) + X(r1)) / 2, Y(62) + 46, 'hyperventilation', 12, G, 'middle'))
    o.append(txt(X(0.94), Y(30), 'Carbohydrate', 15, '#fff', 'middle', 700))
    o.append(txt(X(0.77), Y(72), 'Fat', 15, G, 'middle', 700))
    # rest marker
    o.append(f'<line x1="{X(0.80):.1f}" y1="{Y1}" x2="{X(0.80):.1f}" y2="{Y0}" stroke="{G}" stroke-width="1.3" stroke-dasharray="5 4"/>')
    o.append(txt(X(0.80), Y1 - 8, 'typical at rest', 12, G, 'middle', italic=True))
    o.append(f'<circle cx="{X(0.85):.1f}" cy="{Y(50.7):.1f}" r="4" fill="{G}"/>')
    o.append(txt(X(0.85) - 10, Y(50.7) - 8, '0.85 ≈ half and half', 12, G, 'end'))
    # axes
    o.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" fill="none" stroke="{G}" stroke-width="1.8"/>')
    for p in (0, 25, 50, 75, 100):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(p):.1f}" x2="{X0}" y2="{Y(p):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(p) + 4, str(p), 12, G, 'end'))
    o.append(ylabel(32, (Y0 + Y1) / 2, 'Share of energy (%)'))
    for r in (0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00, 1.05, 1.10, 1.15):
        o.append(f'<line x1="{X(r):.1f}" y1="{Y0}" x2="{X(r):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(r), Y0 + 20, f'{r:.2f}', 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, Y0 + 44, 'Respiratory exchange ratio, V̇CO₂ / V̇O₂', 13, G, 'middle'))
    write('fig-1.svg', 700, 400, '\n'.join(o) + '\n')


def carb_share(x):
    """schematic share of energy from carbohydrate (0..1) at x % of VO2max"""
    return 0.20 + 0.80 / (1 + math.exp(-(x - 58) / 11))


def fig2():
    o = []
    X0, X1 = 90, 660
    a0, a1 = 20, 100
    X = lambda x: X0 + (x - a0) / (a1 - a0) * (X1 - X0)
    xs = [a0 + k * 0.5 for k in range(int((a1 - a0) / 0.5) + 1)]
    # top panel: share
    T0, T1 = 250, 50
    Yt = lambda p: T0 - p / 100 * (T0 - T1)
    c = [(X(x), Yt(100 * carb_share(x))) for x in xs]
    f = [(X(x), Yt(100 - 100 * carb_share(x))) for x in xs]
    o.append(f'<path d="{path(c)}" fill="none" stroke="{ACC}" stroke-width="3"/>')
    o.append(f'<path d="{path(f)}" fill="none" stroke="{G}" stroke-width="3"/>')
    xc = 58 - 11 * math.log(80 / 30 - 1)
    o.append(f'<line x1="{X(xc):.1f}" y1="{T1}" x2="{X(xc):.1f}" y2="{T0}" stroke="{G}" stroke-width="1.3" stroke-dasharray="5 4"/>')
    o.append(txt(X(xc) + 6, T1 + 16, 'crossover', 12, G, 'start', italic=True))
    o.append(txt(X(78), Yt(70), 'Carbohydrate', 14, ACC, 'start', 700))
    o.append(txt(X(88), Yt(18), 'Fat', 14, G, 'end', 700))
    o.append(f'<rect x="{X0}" y="{T1}" width="{X1 - X0}" height="{T0 - T1}" fill="none" stroke="{G}" stroke-width="1.8"/>')
    for p in (0, 50, 100):
        o.append(f'<line x1="{X0 - 5}" y1="{Yt(p):.1f}" x2="{X0}" y2="{Yt(p):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Yt(p) + 4, str(p), 12, G, 'end'))
    o.append(ylabel(38, (T0 + T1) / 2, 'Share of energy (%)'))
    # bottom panel: energy rate from each fuel, stacked (VO2max 4 l/min, ~20.5 kJ per litre)
    B0, B1 = 520, 290
    emax = 85
    Yb = lambda e: B0 - e / emax * (B0 - B1)
    E = lambda x: x / 100 * 82
    fat = [(X(x), Yb(E(x) * (1 - carb_share(x)))) for x in xs]
    tot = [(X(x), Yb(E(x))) for x in xs]
    o.append(f'<path d="M{X(a0):.1f},{B0} L{path(fat)[1:]} L{X(a1):.1f},{B0} z" fill="#d9d9d9"/>')
    o.append(f'<path d="{path(fat)} L{path(list(reversed(tot)))[1:]} z" fill="{ACCL}"/>')
    o.append(f'<path d="{path(tot)}" fill="none" stroke="{ACC}" stroke-width="1.6"/>')
    o.append(f'<path d="{path(fat)}" fill="none" stroke="{G}" stroke-width="2.4"/>')
    fm = max(xs, key=lambda x: E(x) * (1 - carb_share(x)))
    yfm = Yb(E(fm) * (1 - carb_share(fm)))
    o.append(f'<line x1="{X(fm):.1f}" y1="{yfm:.1f}" x2="{X(fm):.1f}" y2="{B0}" stroke="{G}" stroke-width="1.3" stroke-dasharray="5 4"/>')
    o.append(f'<circle cx="{X(fm):.1f}" cy="{yfm:.1f}" r="4.5" fill="{G}"/>')
    o.append(txt(X(fm), yfm - 12, 'Fatmax', 13, G, 'middle', 700))
    o.append(txt(X(80), Yb(40), 'from carbohydrate', 13, G, 'middle', 600))
    o.append(txt(X(32), Yb(6), 'from fat', 13, G, 'middle', 600))
    o.append(f'<rect x="{X0}" y="{B1}" width="{X1 - X0}" height="{B0 - B1}" fill="none" stroke="{G}" stroke-width="1.8"/>')
    for e in (0, 20, 40, 60, 80):
        o.append(f'<line x1="{X0 - 5}" y1="{Yb(e):.1f}" x2="{X0}" y2="{Yb(e):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Yb(e) + 4, str(e), 12, G, 'end'))
    o.append(ylabel(38, (B0 + B1) / 2, 'Energy use (kJ/min)'))
    for x in (20, 40, 60, 80, 100):
        o.append(f'<line x1="{X(x):.1f}" y1="{B0}" x2="{X(x):.1f}" y2="{B0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(x), B0 + 20, str(x), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, B0 + 44, 'Exercise intensity (% of maximal oxygen uptake)', 13, G, 'middle'))
    write('fig-2.svg', 700, 580, '\n'.join(o) + '\n')


def fig3():
    o = []
    X0, X1, Y0, Y1 = 80, 680, 330, 60
    t0, t1 = -2, 16
    vmax = 3.4
    X = lambda t: X0 + (t - t0) / (t1 - t0) * (X1 - X0)
    Y = lambda v: Y0 - v / vmax * (Y0 - Y1)
    rest, req, tau, tend = 0.3, 3.0, 0.5, 4
    A1, tau1, A2, tau2 = 2.2, 0.6, 0.5, 6.0
    on = lambda t: rest + (req - rest) * (1 - math.exp(-t / tau))
    vend = on(tend)
    s = (vend - rest) / (A1 + A2)
    slow = lambda t: rest + A2 * s * math.exp(-(t - tend) / tau2)
    rec = lambda t: slow(t) + A1 * s * math.exp(-(t - tend) / tau1)
    ex = [i * 0.02 for i in range(int(tend / 0.02) + 1)]
    rc = [tend + i * 0.04 for i in range(int((t1 - tend) / 0.04) + 1)]
    # oxygen deficit
    o.append(f'<path d="M{X(0):.1f},{Y(req):.1f} {path([(X(t), Y(on(t))) for t in ex])[1:]} L{X(tend):.1f},{Y(req):.1f} z" fill="url(#hatch)"/>')
    # slow and fast components
    o.append(f'<path d="M{X(tend):.1f},{Y(rest):.1f} {path([(X(t), Y(slow(t))) for t in rc])[1:]} L{X(t1):.1f},{Y(rest):.1f} z" fill="#d9d9d9"/>')
    o.append(f'<path d="{path([(X(t), Y(rec(t))) for t in rc])} {path([(X(t), Y(slow(t))) for t in reversed(rc)]).replace("M", "L", 1)} z" fill="{ACC}" fill-opacity="0.85"/>')
    o.append(f'<path d="{path([(X(t), Y(slow(t))) for t in rc])}" fill="none" stroke="#888" stroke-width="1.3" stroke-dasharray="4 3"/>')
    # required level and rest
    o.append(f'<line x1="{X(0):.1f}" y1="{Y(req):.1f}" x2="{X(tend):.1f}" y2="{Y(req):.1f}" stroke="{G}" stroke-width="1.4" stroke-dasharray="6 4"/>')
    o.append(f'<line x1="{X0}" y1="{Y(rest):.1f}" x2="{X1}" y2="{Y(rest):.1f}" stroke="#888" stroke-width="1.2" stroke-dasharray="3 3"/>')
    # oxygen uptake curve
    pts = [(X(t0), Y(rest)), (X(0), Y(rest))] + [(X(t), Y(on(t))) for t in ex] + [(X(t), Y(rec(t))) for t in rc]
    o.append(f'<path d="{path(pts)}" fill="none" stroke="{G}" stroke-width="2.6"/>')
    # labels
    o.append(txt(X(0.35), Y(req) - 10, 'oxygen deficit', 12, G, 'start', 600))
    o.append(f'<path d="M{X(0.5):.1f},{Y(req) - 6:.1f} L{X(0.22):.1f},{Y(2.6):.1f}" stroke="{G}" stroke-width="1.2" marker-end="url(#ag)"/>')
    o.append(txt(X(2.8), Y(req) + 22, 'steady state', 12, G, 'middle', italic=True))
    o.append(txt(X(5.4), Y(1.75), 'fast component', 13, ACC, 'start', 700))
    o.append(txt(X(5.4), Y(1.75) + 16, 'rebuilding phosphocreatine', 11, G))
    o.append(txt(X(5.4), Y(1.75) + 30, 'area = A₁τ₁', 11, G))
    o.append(f'<path d="M{X(5.3):.1f},{Y(1.68):.1f} L{X(4.45):.1f},{Y(1.25):.1f}" stroke="{G}" stroke-width="1.2" marker-end="url(#ag)"/>')
    o.append(txt(X(11), Y(0.95), 'slow component', 13, G, 'middle', 700))
    o.append(f'<path d="M{X(11):.1f},{Y(0.9) + 4:.1f} L{X(10):.1f},{Y(0.42):.1f}" stroke="{G}" stroke-width="1.2" marker-end="url(#ag)"/>')
    o.append(txt(X(-1), Y(rest) - 8, 'rest', 12, '#777', 'middle', italic=True))
    o.append(txt(X(8), Y(req) + 4, 'EPOC', 15, G, 'start', 700))
    # exercise bar
    o.append(f'<rect x="{X(0):.1f}" y="{Y0 + 30}" width="{X(tend) - X(0):.1f}" height="8" fill="{G}"/>')
    o.append(txt((X(0) + X(tend)) / 2, Y0 + 54, 'exercise', 12, G, 'middle', 600))
    # axes
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{G}" stroke-width="1.8"/>')
    for t in range(0, 13, 4):
        o.append(f'<line x1="{X(t):.1f}" y1="{Y0}" x2="{X(t):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(t), Y0 + 20, str(t), 12, G, 'middle'))
    o.append(f'<line x1="{X(16):.1f}" y1="{Y0}" x2="{X(16):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
    o.append(txt(X(16), Y0 + 20, '16 min', 12, G, 'middle'))
    o.append(ylabel(40, (Y0 + Y1) / 2, 'Oxygen uptake'))
    write('fig-3.svg', 720, 400, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
