"""Figures for 'Anaerobic metabolism and lactate'.
Run from the repo root: python3 tools/fig_lactate.py
  -> posts/anaerobic-metabolism-and-lactate/fig-1.svg  (lactate shuttle: fast fibre -> slow fibre, blood, heart, liver)
  -> posts/anaerobic-metabolism-and-lactate/fig-2.svg  (blood lactate and ventilation in an incremental test with the
     first and second thresholds; schematic exponential lactate curve and piecewise ventilation)"""
import math

DIR = 'posts/anaerobic-metabolism-and-lactate/'
ACC = '#c08a45'
ACCL = '#f1dcbc'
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


def arrow(d, col=G, w=2, mk='ag', dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"{da}/>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def mito(cx, cy, rx=26, ry=13):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{ACCL}" stroke="{ACC}" stroke-width="1.6"/>'
            f'<path d="M{cx - rx + 8},{cy} q{(rx - 8) / 4:.1f},-{ry * 0.6:.1f} {(rx - 8) / 2:.1f},0 t{(rx - 8) / 2:.1f},0 t{(rx - 8) / 2:.1f},0 t{(rx - 8) / 2:.1f},0" '
            f'fill="none" stroke="{ACC}" stroke-width="1.1"/>')


def mct(x, y):
    return f'<rect x="{x - 5}" y="{y - 11}" width="10" height="22" rx="3" fill="{ACC}"/>'


def fig1():
    o = []
    # fibres
    o.append(f'<rect x="30" y="50" width="230" height="190" rx="18" fill="#fafafa" stroke="{G}" stroke-width="2.2"/>')
    o.append(f'<rect x="330" y="50" width="230" height="190" rx="18" fill="#fafafa" stroke="{G}" stroke-width="2.2"/>')
    o.append(txt(145, 38, 'Fast fibre', 14, G, 'middle', 700))
    o.append(txt(445, 38, 'Slow fibre', 14, G, 'middle', 700))
    # fast fibre contents
    o.append(txt(60, 86, 'Glycogen', 13, G, 'start', 600))
    o.append(arrow('M90,94 L90,128', G, 2.6))
    o.append(txt(98, 116, 'glycolysis (fast)', 11, '#777', italic=True))
    o.append(txt(60, 148, 'Pyruvate', 13, G, 'start', 600))
    o.append(arrow('M122,140 L186,114', G, 1.2))
    o.append(mito(214, 108, 24, 12))
    o.append(txt(214, 136, 'few mitochondria', 10, '#777', 'middle'))
    o.append(arrow('M90,156 L90,190', G, 2.6))
    o.append(txt(60, 210, 'Lactate', 13, ACC, 'start', 700))
    o.append(mct(260, 150))
    o.append(mct(330, 150))
    # fast -> slow
    o.append(arrow('M124,204 C200,206 240,152 324,150', ACC, 2.4, 'aa'))
    # slow fibre contents
    o.append(txt(350, 156, 'Lactate', 13, ACC, 'start', 700))
    o.append(arrow('M378,164 L378,186', G, 2))
    o.append(txt(350, 206, 'Pyruvate', 13, G, 'start', 600))
    o.append(arrow('M418,202 L452,190', G, 2))
    o.append(mito(490, 180))
    o.append(mito(480, 110))
    o.append(mito(400, 92, 22, 11))
    o.append(txt(490, 214, 'oxidised: ATP,', 11, G, 'middle'))
    o.append(txt(490, 228, 'CO₂ and H₂O', 11, G, 'middle'))
    # blood
    o.append(f'<rect x="30" y="290" width="710" height="44" rx="22" fill="{ACCL}" fill-opacity="0.45" stroke="{ACC}" stroke-width="1.6"/>')
    o.append(txt(50, 317, 'Blood', 13, G, 'start', 700))
    o.append(mct(90, 240))
    o.append(arrow('M90,226 L90,284', ACC, 2.4, 'aa'))
    o.append(txt(98, 268, 'lactate', 11, ACC, 'start', 600))
    o.append(mct(445, 240))
    o.append(arrow('M445,288 L445,254', ACC, 2, 'aa'))
    # heart and liver
    o.append(f'<rect x="610" y="50" width="130" height="80" rx="14" fill="#fafafa" stroke="{G}" stroke-width="2"/>')
    o.append(txt(675, 80, 'Heart', 14, G, 'middle', 700))
    o.append(txt(675, 99, 'lactate', 11, G, 'middle'))
    o.append(txt(675, 113, 'oxidised as fuel', 11, G, 'middle'))
    o.append(f'<rect x="610" y="160" width="130" height="80" rx="14" fill="#fafafa" stroke="{G}" stroke-width="2"/>')
    o.append(txt(675, 190, 'Liver', 14, G, 'middle', 700))
    o.append(txt(675, 209, 'lactate → glucose', 11, G, 'middle'))
    o.append(txt(675, 223, '(Cori cycle)', 11, G, 'middle'))
    o.append(arrow('M592,288 C592,200 592,110 604,92', ACC, 2, 'aa'))
    o.append(arrow('M640,288 L640,248', ACC, 2, 'aa'))
    o.append(arrow('M710,246 L710,284', G, 1.6, 'ag', '4 3'))
    o.append(txt(716, 270, 'glucose', 11, G))
    # legend
    o.append(mct(48, 370))
    o.append(txt(62, 375, 'monocarboxylate transporter', 12, G))
    o.append(mito(300, 370, 20, 10))
    o.append(txt(328, 375, 'mitochondrion', 12, G))
    write('fig-1.svg', 760, 395, '\n'.join(o) + '\n')


def lac(x):
    return 0.9 + 0.05 * math.exp(0.085 * (x - 40))


def sp(z, k=2.5):
    return k * math.log1p(math.exp(z / k))


def ve(x):
    return 30 + 1.1 * (x - 30) + 1.0 * sp(x - 62) + 2.5 * sp(x - 85)


def fig2():
    o = []
    X0, X1 = 90, 670
    a0, a1 = 30, 100
    X = lambda x: X0 + (x - a0) / (a1 - a0) * (X1 - X0)
    xs = [a0 + k * 0.25 for k in range(int((a1 - a0) / 0.25) + 1)]
    t1, t2 = 62, 85
    T0, T1 = 270, 60
    B0, B1 = 500, 320
    # zones
    for xa, xb, lab, fill in ((a0, t1, 'easy', '#fff'), (t1, t2, 'moderate', '#f7f7f7'), (t2, a1, 'hard', '#ececec')):
        o.append(f'<rect x="{X(xa):.1f}" y="{T1}" width="{X(xb) - X(xa):.1f}" height="{B0 - T1}" fill="{fill}"/>')
        o.append(txt((X(xa) + X(xb)) / 2, T1 - 10, lab, 12, '#777', 'middle', italic=True))
    for t, lab in ((t1, 'first threshold'), (t2, 'second threshold')):
        o.append(f'<line x1="{X(t):.1f}" y1="{T1}" x2="{X(t):.1f}" y2="{B0}" stroke="{G}" stroke-width="1.3" stroke-dasharray="5 4"/>')
        o.append(txt(X(t) - 6, T1 + 16, lab, 12, G, 'end', 700))
    # top: lactate
    lmax = 10
    Yt = lambda v: T0 - v / lmax * (T0 - T1)
    o.append(f'<path d="M{" L".join(f"{X(x):.1f},{Yt(lac(x)):.1f}" for x in xs)}" fill="none" stroke="{ACC}" stroke-width="3"/>')
    for t in (t1, t2):
        o.append(f'<circle cx="{X(t):.1f}" cy="{Yt(lac(t)):.1f}" r="4.5" fill="{ACC}"/>')
    o.append(txt(X(40), Yt(1) - 12, 'Blood lactate', 14, ACC, 'start', 700))
    o.append(f'<rect x="{X0}" y="{T1}" width="{X1 - X0}" height="{T0 - T1}" fill="none" stroke="{G}" stroke-width="1.8"/>')
    for v in (0, 2, 4, 6, 8, 10):
        o.append(f'<line x1="{X0 - 5}" y1="{Yt(v):.1f}" x2="{X0}" y2="{Yt(v):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Yt(v) + 4, str(v), 12, G, 'end'))
    o.append(ylabel(40, (T0 + T1) / 2, 'Lactate (mmol/l)'))
    # bottom: ventilation
    vmax = 200
    Yb = lambda v: B0 - v / vmax * (B0 - B1)
    o.append(f'<path d="M{X(a0):.1f},{Yb(ve(a0)):.1f} L{X(a1):.1f},{Yb(30 + 1.1 * (a1 - 30)):.1f}" fill="none" stroke="#999" stroke-width="1.3" stroke-dasharray="4 3"/>')
    o.append(f'<path d="M{" L".join(f"{X(x):.1f},{Yb(ve(x)):.1f}" for x in xs)}" fill="none" stroke="{G}" stroke-width="3"/>')
    o.append(txt(X(40), Yb(ve(40)) - 14, 'Ventilation', 14, G, 'start', 700))
    o.append(txt(X(97), Yb(30 + 1.1 * 67) + 18, 'initial trend', 11, '#777', 'end', italic=True))
    o.append(f'<rect x="{X0}" y="{B1}" width="{X1 - X0}" height="{B0 - B1}" fill="none" stroke="{G}" stroke-width="1.8"/>')
    for v in (0, 50, 100, 150, 200):
        o.append(f'<line x1="{X0 - 5}" y1="{Yb(v):.1f}" x2="{X0}" y2="{Yb(v):.1f}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X0 - 9, Yb(v) + 4, str(v), 12, G, 'end'))
    o.append(ylabel(40, (B0 + B1) / 2, 'Ventilation (l/min)'))
    for x in range(30, 101, 10):
        o.append(f'<line x1="{X(x):.1f}" y1="{B0}" x2="{X(x):.1f}" y2="{B0 + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(x), B0 + 20, str(x), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, B0 + 44, 'Exercise intensity (% of maximal oxygen uptake)', 13, G, 'middle'))
    write('fig-2.svg', 700, 560, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
