"""Figures for 'How blood carries oxygen'.
Run from the repo root: python3 tools/fig_blood.py
  -> posts/how-blood-carries-oxygen/fig-1.svg  (oxygen dissociation curve, Hill equation n = 2.7, P50 = 26.8 mmHg;
     right-shifted curve P50 = 35 mmHg for the Bohr effect)
  -> posts/how-blood-carries-oxygen/fig-2.svg  (centrifuged blood sample: plasma, buffy coat, red cells)
  -> posts/how-blood-carries-oxygen/fig-3.svg  (body water compartments for a 70 kg adult)"""

DIR = 'posts/how-blood-carries-oxygen/'
ACC = '#b8648a'
ACCL = '#f3d7e3'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.5" markerHeight="3.5" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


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


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def sat(p, p50=26.8, n=2.7):
    return 100 * p ** n / (p ** n + p50 ** n) if p > 0 else 0


def fig1():
    o = []
    X0, X1, Y0, Y1 = 80, 660, 360, 40
    pmax = 110
    X = lambda p: X0 + p / pmax * (X1 - X0)
    Y = lambda s: Y0 - s / 100 * (Y0 - Y1)
    ps = [k * 0.25 for k in range(int(pmax / 0.25) + 1)]
    o.append(f'<path d="{path([(X(p), Y(sat(p, 35))) for p in ps])}" fill="none" stroke="{G}" stroke-width="2" stroke-dasharray="6 4"/>')
    o.append(f'<path d="{path([(X(p), Y(sat(p))) for p in ps])}" fill="none" stroke="{ACC}" stroke-width="3"/>')
    # points
    pts = [(100, sat(100), 'arterial blood', 'end', -10, -14),
           (40, sat(40), 'venous blood at rest', 'end', -12, -6),
           (20, sat(20), 'working muscle', 'start', 12, 4)]
    for p, s, lab, anc, dx, dy in pts:
        o.append(f'<line x1="{X(p):.1f}" y1="{Y(s):.1f}" x2="{X(p):.1f}" y2="{Y0}" stroke="#bbb" stroke-width="1" stroke-dasharray="3 3"/>')
        o.append(f'<circle cx="{X(p):.1f}" cy="{Y(s):.1f}" r="5" fill="{ACC}"/>')
        o.append(txt(X(p) + dx, Y(s) + dy, f'{lab} ({s:.0f} %)', 12, G, anc, 600))
    s2 = sat(20, 35)
    o.append(f'<circle cx="{X(20):.1f}" cy="{Y(s2):.1f}" r="5" fill="{G}"/>')
    o.append(f'<path d="M{X(20) - 10:.1f},{Y(sat(20)) + 4:.1f} L{X(20) - 10:.1f},{Y(s2) - 4:.1f}" stroke="{G}" stroke-width="1.4" marker-end="url(#ag)"/>')
    o.append(txt(X(20) + 12, Y(s2) + 6, f'with the Bohr effect ({s2:.0f} %)', 12, G, 'start', 600))
    # region notes
    o.append(txt(X(78), Y(79), 'flat: full loading in the lungs', 12, '#777', 'middle', italic=True))
    o.append(txt(X(54), Y(48), 'right shift: lower pH,', 12, G, 'start', 600))
    o.append(txt(X(54), Y(48) + 15, 'more CO₂, higher temperature', 12, G))
    o.append(f'<line x1="{X(52):.1f}" y1="{Y(50):.1f}" x2="{X(38):.1f}" y2="{Y(sat(38, 35)) - 2:.1f}" stroke="#999" stroke-width="1"/>')
    # axes
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{G}" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{G}" stroke-width="1.8"/>')
    for s in range(0, 101, 25):
        o.append(f'<line x1="{X0 - 5}" y1="{Y(s):.1f}" x2="{X0}" y2="{Y(s):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Y(s) + 4, str(s), 12, G, 'end'))
    o.append(ylabel(34, (Y0 + Y1) / 2, 'Haemoglobin saturation (%)'))
    for p in range(0, 111, 20):
        o.append(f'<line x1="{X(p):.1f}" y1="{Y0}" x2="{X(p):.1f}" y2="{Y0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(p), Y0 + 20, str(p), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, Y0 + 44, 'Oxygen partial pressure (mmHg)', 13, G, 'middle'))
    write('fig-1.svg', 700, 420, '\n'.join(o) + '\n')


def fig2():
    o = []
    x, w, top, bot = 160, 70, 50, 370
    h = bot - top
    yp = top + 0.12 * h           # liquid surface
    liquid = bot - yp
    ybuf = yp + 0.55 * liquid
    yred = ybuf + 6
    o.append(f'<clipPath id="tube"><path d="M{x},{top} L{x},{bot - w / 2} A{w / 2},{w / 2} 0 0 0 {x + w},{bot - w / 2} L{x + w},{top} z"/></clipPath>')
    o.append('<g clip-path="url(#tube)">')
    o.append(f'<rect x="{x}" y="{yp:.1f}" width="{w}" height="{ybuf - yp:.1f}" fill="#f7efd6"/>')
    o.append(f'<rect x="{x}" y="{ybuf:.1f}" width="{w}" height="6" fill="#e8e8e8"/>')
    o.append(f'<rect x="{x}" y="{yred:.1f}" width="{w}" height="{bot - yred:.1f}" fill="{ACC}"/>')
    o.append('</g>')
    o.append(f'<path d="M{x},{top} L{x},{bot - w / 2} A{w / 2},{w / 2} 0 0 0 {x + w},{bot - w / 2} L{x + w},{top}" fill="none" stroke="{G}" stroke-width="2.4"/>')
    o.append(f'<line x1="{x - 8}" y1="{top}" x2="{x + w + 8}" y2="{top}" stroke="{G}" stroke-width="2.4"/>')

    def br(ya, yb, lab, sub):
        bx = x + w + 18
        o.append(f'<path d="M{bx - 6},{ya:.1f} L{bx},{ya:.1f} L{bx},{yb:.1f} L{bx - 6},{yb:.1f}" fill="none" stroke="{G}" stroke-width="1.6"/>')
        ym = (ya + yb) / 2
        o.append(txt(bx + 10, ym - 2, lab, 13, G, 'start', 700))
        o.append(txt(bx + 10, ym + 14, sub, 12, G))
    br(yp, ybuf, 'Plasma ≈ 55 %', 'water, proteins, electrolytes')
    br(yred, bot, 'Red cells ≈ 45 %', 'the haematocrit')
    o.append(f'<line x1="{x + w + 4}" y1="{ybuf + 3:.1f}" x2="{x + w + 70}" y2="{ybuf + 3:.1f}" stroke="#999" stroke-width="1"/>')
    o.append(txt(x + w + 76, ybuf + 7, 'white cells and platelets, &lt; 1 %', 12, '#777', 'start', italic=True))
    write('fig-2.svg', 600, 400, '\n'.join(o) + '\n')


def fig3():
    o = []
    x0, x1, y0, y1 = 40, 630, 90, 300
    total = 42
    X = lambda v: x0 + v / total * (x1 - x0)
    icf, isf, pl = 28, 11, 3
    o.append(txt((x0 + x1) / 2, 34, 'Total body water ≈ 60 % of body mass, about 42 l in a 70 kg adult', 14, G, 'middle', 700))
    o.append(f'<rect x="{x0}" y="{y0}" width="{X(icf) - x0:.1f}" height="{y1 - y0}" fill="{ACCL}" fill-opacity="0.6"/>')
    o.append(f'<rect x="{X(icf):.1f}" y="{y0}" width="{X(icf + isf) - X(icf):.1f}" height="{y1 - y0}" fill="#f2f2f2"/>')
    o.append(f'<rect x="{X(icf + isf):.1f}" y="{y0}" width="{x1 - X(icf + isf):.1f}" height="{y1 - y0}" fill="{ACC}" fill-opacity="0.8"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="{G}" stroke-width="2"/>')
    o.append(f'<line x1="{X(icf):.1f}" y1="{y0}" x2="{X(icf):.1f}" y2="{y1}" stroke="{G}" stroke-width="4"/>')
    o.append(f'<line x1="{X(icf + isf):.1f}" y1="{y0}" x2="{X(icf + isf):.1f}" y2="{y1}" stroke="{G}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    cx = (x0 + X(icf)) / 2
    o.append(txt(cx, 168, 'Inside the cells', 15, G, 'middle', 700))
    o.append(txt(cx, 188, '≈ 28 l, two thirds', 13, G, 'middle'))
    o.append(txt(cx, 222, 'K⁺ high, Na⁺ low', 13, ACC, 'middle', 700))
    cx = (X(icf) + X(icf + isf)) / 2
    o.append(txt(cx, 168, 'Between', 13, G, 'middle', 700))
    o.append(txt(cx, 184, 'the cells', 13, G, 'middle', 700))
    o.append(txt(cx, 204, '≈ 11 l', 12, G, 'middle'))
    cx = (X(icf + isf) + x1) / 2
    o.append(txt(x1 + 10, 168, 'Plasma', 13, ACC, 'start', 700))
    o.append(txt(x1 + 10, 186, '≈ 3 l', 12, G))
    # extracellular bracket
    ya = y0 - 12
    o.append(f'<path d="M{X(icf) + 3:.1f},{ya + 6} L{X(icf) + 3:.1f},{ya} L{x1:.1f},{ya} L{x1:.1f},{ya + 6}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    o.append(txt((X(icf) + x1) / 2, ya - 8, 'outside the cells ≈ 14 l: Na⁺ high, K⁺ low', 12, G, 'middle', 600))
    # membrane labels
    o.append(txt(X(icf), y1 + 22, 'cell membrane', 12, G, 'middle', 600))
    o.append(txt(X(icf + isf), y1 + 40, 'capillary wall', 12, G, 'middle', 600))
    o.append(f'<line x1="{X(icf + isf):.1f}" y1="{y1 + 2}" x2="{X(icf + isf):.1f}" y2="{y1 + 27}" stroke="#999" stroke-width="1"/>')
    o.append(txt(x0, y1 + 70, 'Water moves freely between the compartments, following the osmolality.', 12, '#777', 'start', italic=True))
    write('fig-3.svg', 720, 385, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
