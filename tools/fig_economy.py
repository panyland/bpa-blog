"""Figures for 'Mechanical efficiency and movement economy'.
Run from the repo root: python3 tools/fig_economy.py
  -> posts/mechanical-efficiency-and-movement-economy/fig-1.svg  (energy flow: fuel -> ATP -> work, heat losses)
  -> posts/mechanical-efficiency-and-movement-economy/fig-2.svg  (cycling: metabolic vs mechanical power,
     gross and delta efficiency; schematic line, intercept 250 W, slope 1/0.26)
  -> posts/mechanical-efficiency-and-movement-economy/fig-3.svg  (oxygen uptake vs running speed for two runners
     with the same VO2max, economy 190 vs 210 ml/kg/km)"""

DIR = 'posts/mechanical-efficiency-and-movement-economy/'
ACC = '#c08a45'
ACCL = '#f1dcbc'
HEAT = '#d9d9d9'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="ag2" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, italic=False):
    w = f' font-weight="{weight}"' if weight else ''
    i = ' font-style="italic"' if italic else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{i}>{s}</text>'


def ylabel(x, y, s):
    return f'<text transform="translate({x},{y}) rotate(-90)" text-anchor="middle" {FONT} font-size="13" fill="{G}">{s}</text>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def branch(x, ytop, ybot, ri, yend):
    """ribbon leaving a horizontal band at x, between ytop and ybot, turning down; inner radius ri"""
    w = ybot - ytop
    ro = ri + w
    return (f'<path d="M{x},{ybot} A{ri},{ri} 0 0 1 {x + ri},{ybot + ri} L{x + ri},{yend} '
            f'L{x + ro},{yend} L{x + ro},{ybot + ri} A{ro},{ro} 0 0 0 {x},{ytop} z" fill="{HEAT}"/>'
            f'<path d="M{x + ri - 10},{yend} L{x + ro + 10},{yend} L{x + (ri + ro) / 2},{yend + 24} z" fill="{HEAT}"/>')


def fig1():
    o = []
    k = 1.6
    top = 70
    fuel, atp, work = 100, 55, 25
    yf, ya, yw = top + fuel * k, top + atp * k, top + work * k
    x1, x2, x3 = 230, 450, 630
    o.append(f'<rect x="40" y="{top}" width="{x1 - 40}" height="{fuel * k}" fill="{ACC}"/>')
    o.append(f'<rect x="{x1 - 1}" y="{top}" width="{x2 - x1 + 2}" height="{atp * k}" fill="{ACC}" fill-opacity="0.8"/>')
    o.append(f'<rect x="{x2 - 1}" y="{top}" width="{x3 - x2 + 1}" height="{work * k}" fill="{ACC}" fill-opacity="0.65"/>')
    o.append(f'<path d="M{x3},{top - 12} L{x3 + 44},{top + work * k / 2} L{x3},{yw + 12} z" fill="{ACC}" fill-opacity="0.65"/>')
    o.append(branch(x1, ya, yf, 20, 330))
    o.append(branch(x2, yw, ya, 20, 330))
    # labels
    o.append(txt(135, top - 14, 'Fuel', 14, G, 'middle', 700))
    o.append(txt(x1 + (x2 - x1) / 2 + 40, top - 14, 'ATP', 14, G, 'middle', 700))
    o.append(txt(x3 - 10, top - 14, 'Mechanical work', 14, G, 'end', 700))
    o.append(txt(135, top + fuel * k / 2 + 6, '100 %', 16, '#fff', 'middle', 700))
    o.append(txt(x1 + 150, top + atp * k / 2 + 6, '≈ 55 %', 15, '#fff', 'middle', 700))
    o.append(txt(x2 + 90, top + work * k / 2 + 5, '≈ 25 %', 14, '#fff', 'middle', 700))
    for x, w, pct, lab in ((x1, fuel - atp, '≈ 45 %', 'producing ATP'), (x2, atp - work, '≈ 30 %', 'cross-bridge cycle')):
        cx = x + 20 + w * k / 2
        o.append(txt(cx, 278, pct, 13, G, 'middle', 700))
        o.append(txt(cx, 378, 'Heat from', 13, G, 'middle', 600))
        o.append(txt(cx, 394, lab, 13, G, 'middle', 600))
    write('fig-1.svg', 720, 410, '\n'.join(o) + '\n')


def fig2():
    o = []
    X0, X1, Y0, Y1 = 90, 670, 360, 40
    pmax, mmax = 350, 1600
    X = lambda p: X0 + p / pmax * (X1 - X0)
    Y = lambda m: Y0 - m / mmax * (Y0 - Y1)
    met = lambda p: 250 + p / 0.26
    # rest level
    o.append(f'<line x1="{X0}" y1="{Y(100):.1f}" x2="{X1}" y2="{Y(100):.1f}" stroke="#888" stroke-width="1.2" stroke-dasharray="3 3"/>')
    o.append(txt(X1 - 6, Y(100) - 7, 'resting metabolism', 11, '#777', 'end', italic=True))
    # line
    o.append(f'<line x1="{X(0):.1f}" y1="{Y(met(0)):.1f}" x2="{X(pmax):.1f}" y2="{Y(met(pmax)):.1f}" stroke="{G}" stroke-width="2.6"/>')
    # gross efficiency at 200 W
    p = 200
    o.append(f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(p):.1f}" y2="{Y(met(p)):.1f}" stroke="{ACC}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    o.append(f'<line x1="{X(p):.1f}" y1="{Y(met(p)):.1f}" x2="{X(p):.1f}" y2="{Y0}" stroke="#999" stroke-width="1.1" stroke-dasharray="3 3"/>')
    o.append(f'<line x1="{X0}" y1="{Y(met(p)):.1f}" x2="{X(p):.1f}" y2="{Y(met(p)):.1f}" stroke="#999" stroke-width="1.1" stroke-dasharray="3 3"/>')
    o.append(f'<circle cx="{X(p):.1f}" cy="{Y(met(p)):.1f}" r="5" fill="{ACC}"/>')
    ge = p / met(p) * 100
    o.append(txt(X(p) - 16, Y(met(p)) - 34, 'Gross efficiency', 13, ACC, 'end', 700))
    o.append(txt(X(p) - 16, Y(met(p)) - 17, f'200 W / {met(p):.0f} W ≈ {ge:.0f} %', 12, G, 'end'))
    # delta efficiency triangle between 250 and 320 W
    pa, pb = 250, 320
    o.append(f'<path d="M{X(pa):.1f},{Y(met(pa)):.1f} L{X(pb):.1f},{Y(met(pa)):.1f} L{X(pb):.1f},{Y(met(pb)):.1f}" fill="none" stroke="{G}" stroke-width="1.4"/>')
    o.append(txt((X(pa) + X(pb)) / 2, Y(met(pa)) + 17, 'ΔP mech', 11, G, 'middle'))
    o.append(txt(X(pb) + 6, (Y(met(pa)) + Y(met(pb))) / 2 + 4, 'ΔP met', 11, G))
    o.append(txt(X(pa) + 10, Y(met(pa)) + 48, 'Delta efficiency', 13, G, 'start', 700))
    o.append(txt(X(pa) + 10, Y(met(pa)) + 65, 'ΔP mech / ΔP met ≈ 26 %', 12, G))
    # axes
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{G}" stroke-width="1.8"/>')
    for m in range(0, 1601, 400):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(m):.1f}" x2="{X0}" y2="{Y(m):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(m) + 4, str(m), 12, G, 'end'))
    o.append(ylabel(32, (Y0 + Y1) / 2, 'Metabolic power (W)'))
    for q in range(0, 351, 50):
        o.append(f'<line x1="{X(q):.1f}" y1="{Y0}" x2="{X(q):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(q), Y0 + 20, str(q), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, Y0 + 44, 'Mechanical power output (W)', 13, G, 'middle'))
    write('fig-2.svg', 700, 420, '\n'.join(o) + '\n')


def fig3():
    o = []
    X0, X1, Y0, Y1 = 90, 670, 350, 50
    v0, v1, q0, q1 = 10, 22, 30, 72
    X = lambda v: X0 + (v - v0) / (v1 - v0) * (X1 - X0)
    Y = lambda q: Y0 - (q - q0) / (q1 - q0) * (Y0 - Y1)
    vmax = 65
    runners = [(190, ACC, 'more economical', '190 ml/kg/km'), (210, G, 'less economical', '210 ml/kg/km')]
    o.append(f'<line x1="{X0}" y1="{Y(vmax):.1f}" x2="{X1}" y2="{Y(vmax):.1f}" stroke="{G}" stroke-width="1.4" stroke-dasharray="6 4"/>')
    o.append(txt(X0 + 8, Y(vmax) - 8, 'maximal oxygen uptake, same for both', 12, G, 'start', italic=True))
    for c, col, lab, econ in runners:
        q = lambda v: c / 1000 * v * 1000 / 60
        vend = vmax * 60 / c
        va = max(v0, q0 * 60 / c)
        o.append(f'<line x1="{X(va):.1f}" y1="{Y(q(va)):.1f}" x2="{X(vend):.1f}" y2="{Y(vmax):.1f}" stroke="{col}" stroke-width="3"/>')
        o.append(f'<line x1="{X(vend):.1f}" y1="{Y(vmax):.1f}" x2="{X(vend):.1f}" y2="{Y0}" stroke="{col}" stroke-width="1.3" stroke-dasharray="3 3"/>')
        o.append(f'<circle cx="{X(vend):.1f}" cy="{Y(vmax):.1f}" r="5" fill="{col}"/>')
        o.append(txt(X(vend) + (-6 if c == 210 else 6), Y0 - 8, f'{vend:.1f} km/h', 11, col, 'end' if c == 210 else 'start', 700))
    # labels on lines
    o.append(txt(X(15.5), Y(190 / 60 * 15.5) + 22, 'more economical', 13, ACC, 'start', 700))
    o.append(txt(X(15.5), Y(190 / 60 * 15.5) + 38, '190 ml/kg/km', 11, ACC))
    o.append(txt(X(13.2), Y(210 / 60 * 13.2) - 30, 'less economical', 13, G, 'end', 700))
    o.append(txt(X(13.2), Y(210 / 60 * 13.2) - 14, '210 ml/kg/km', 11, G, 'end'))
    # difference at 14 km/h
    vs = 14
    qa, qb = 190 / 60 * vs, 210 / 60 * vs
    o.append(f'<line x1="{X(vs):.1f}" y1="{Y(qa) - 4:.1f}" x2="{X(vs):.1f}" y2="{Y(qb) + 4:.1f}" stroke="{G}" stroke-width="1.4" marker-start="url(#ag2)" marker-end="url(#ag2)"/>')
    # axes
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{G}" stroke-width="1.8"/>')
    for q in range(30, 71, 10):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(q):.1f}" x2="{X0}" y2="{Y(q):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(q) + 4, str(q), 12, G, 'end'))
    o.append(ylabel(36, (Y0 + Y1) / 2, 'Oxygen uptake (ml/kg/min)'))
    for v in range(10, 23, 2):
        o.append(f'<line x1="{X(v):.1f}" y1="{Y0}" x2="{X(v):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(v), Y0 + 20, str(v), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, Y0 + 44, 'Running speed (km/h)', 13, G, 'middle'))
    write('fig-3.svg', 700, 410, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
