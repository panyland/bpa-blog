"""Figures for 'Regulating heart rate and blood pressure'.
Run from the repo root: python3 tools/fig_heart.py
  -> posts/regulating-heart-rate-and-blood-pressure/fig-1.svg  (HR, SV and cardiac output vs intensity, untrained;
     schematic: HR 70 -> 195 linear, SV 70 -> 100 ml levelling off, Q = HR x SV)
  -> posts/regulating-heart-rate-and-blood-pressure/fig-2.svg  (distribution of cardiac output, rest 5 l/min vs
     maximal exercise 20 l/min; approximate textbook values)
  -> posts/regulating-heart-rate-and-blood-pressure/fig-3.svg  (baroreflex loop)"""
import math

DIR = 'posts/regulating-heart-rate-and-blood-pressure/'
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


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def fig1():
    o = []
    X0, X1 = 170, 690
    X = lambda x: X0 + x / 100 * (X1 - X0)
    xs = [k * 0.5 for k in range(201)]
    hr = lambda x: 70 + 1.25 * x
    sv = lambda x: 70 + 30 * (1 - math.exp(-x / 15))
    q = lambda x: hr(x) * sv(x) / 1000
    panels = [('Heart rate', '(beats/min)', hr, 0, 200, [0, 100, 200], G),
              ('Stroke volume', '(ml)', sv, 0, 120, [0, 60, 120], G),
              ('Cardiac output', '(l/min)', q, 0, 20, [0, 10, 20], ACC)]
    top, ph, gap = 30, 110, 22
    for k, (name, unit, f, lo, hi, ticks, col) in enumerate(panels):
        y1 = top + k * (ph + gap)
        y0 = y1 + ph
        Y = lambda v: y0 - (v - lo) / (hi - lo) * ph
        o.append(f'<path d="{path([(X(x), Y(f(x))) for x in xs])}" fill="none" stroke="{col}" stroke-width="3"/>')
        o.append(f'<rect x="{X0}" y="{y1}" width="{X1 - X0}" height="{ph}" fill="none" stroke="{G}" stroke-width="1.6"/>')
        for t in ticks:
            o.append(f'<line x1="{X0 - 5}" y1="{Y(t):.1f}" x2="{X0}" y2="{Y(t):.1f}" stroke="{G}" stroke-width="1.5"/>')
            o.append(txt(X0 - 9, Y(t) + 4, str(t), 12, G, 'end'))
        o.append(txt(X0 - 42, (y0 + y1) / 2 - 4, name, 12, col, 'end', 700))
        o.append(txt(X0 - 42, (y0 + y1) / 2 + 12, unit, 11, '#777', 'end'))
        # end values
        o.append(txt(X1 - 6, Y(f(100)) + 18, f'{f(100):.0f}', 12, col, 'end', 700))
        o.append(txt(X(1) + 4, Y(f(0)) - 8, f'{f(0):.0f}' if f(0) >= 10 else f'{f(0):.1f}', 12, col, 'start', 700))
        if k == 1:
            o.append(txt(X(55), Y(100) + 22, 'levels off at moderate intensity', 12, '#777', 'start', italic=True))
    yb = top + 3 * ph + 2 * gap
    for x in range(0, 101, 20):
        o.append(f'<line x1="{X(x):.1f}" y1="{yb}" x2="{X(x):.1f}" y2="{yb + 5}" stroke="{G}" stroke-width="1.5"/>')
        o.append(txt(X(x), yb + 20, 'rest' if x == 0 else str(x), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, yb + 44, 'Exercise intensity (% of maximal oxygen uptake)', 13, G, 'middle'))
    write('fig-1.svg', 720, yb + 60, '\n'.join(o) + '\n')


def fig2():
    o = []
    # (name, rest ml/min, max ml/min, colour, label colour)
    parts = [('Muscles', 1000, 17000, ACC, '#fff'),
             ('Brain', 750, 900, '#7a7a7a', '#fff'),
             ('Heart', 250, 800, '#a3a3a3', G),
             ('Gut and liver', 1250, 500, '#c9c9c9', G),
             ('Kidneys', 1000, 400, '#dedede', G),
             ('Skin', 450, 300, ACCL, G),
             ('Other', 300, 100, '#f2f2f2', G)]
    x0, scale = 150, 540 / 20000
    bars = [('Rest', '5 l/min', 1, 60), ('Maximal exercise', '20 l/min', 2, 150)]
    for lab, tot, idx, y in bars:
        x = x0
        for name, r, m, col, lc in parts:
            v = (r, m)[idx - 1]
            w = v * scale
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="44" fill="{col}" stroke="#fff" stroke-width="1"/>')
            if w > 70:
                o.append(txt(x + w / 2, y + 27, f'{name} {100 * v / (5000 if idx == 1 else 20000):.0f} %', 13, lc, 'middle', 700))
            x += w
        o.append(txt(x0 - 12, y + 20, lab, 13, G, 'end', 700))
        o.append(txt(x0 - 12, y + 36, tot, 12, '#777', 'end'))
    # legend table
    ly = 250
    o.append(txt(330, ly, 'rest', 12, '#777', 'end', italic=True))
    o.append(txt(420, ly, 'maximal', 12, '#777', 'end', italic=True))
    for k, (name, r, m, col, lc) in enumerate(parts):
        y = ly + 22 + k * 22
        o.append(f'<rect x="{150}" y="{y - 12}" width="16" height="16" fill="{col}" stroke="#999" stroke-width="0.6"/>')
        o.append(txt(176, y + 1, name, 12, G))
        o.append(txt(330, y + 1, f'{100 * r / 5000:.0f} %', 12, G, 'end'))
        o.append(txt(420, y + 1, f'{100 * m / 20000:.0f} %', 12, G, 'end'))
        o.append(txt(520, y + 1, f'{r / 1000:.2f} → {m / 1000:.2f} l/min', 11, '#777', 'end'))
    write('fig-2.svg', 720, ly + 22 + 7 * 22 + 10, '\n'.join(o) + '\n')


def box(x, y, w, h, title, lines, col=G, fill='#fafafa'):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{col}" stroke-width="2"/>']
    o.append(txt(x + w / 2, y + (26 if lines else h / 2 + 5), title, 14, col, 'middle', 700))
    for k, l in enumerate(lines):
        o.append(txt(x + w / 2, y + 45 + 15 * k, l, 12, G, 'middle'))
    return ''.join(o)


def fig3():
    o = []
    o.append(box(250, 20, 220, 72, 'Cardiovascular centre', ['in the brainstem']))
    o.append(box(500, 160, 220, 88, 'Heart and vessels', ['heart rate and force,', 'diameter of arterioles', 'and veins']))
    o.append(box(250, 318, 220, 66, 'Blood pressure', [], ACC, ACCL))
    o.append(box(20, 160, 210, 88, 'Baroreceptors', ['in the carotid sinus', 'and the aortic arch']))
    o.append(f'<path d="M476,56 C580,56 610,90 610,152" fill="none" stroke="{G}" stroke-width="2.2" marker-end="url(#ag)"/>')
    o.append(txt(600, 30, 'parasympathetic and', 12, G, 'middle', 600))
    o.append(txt(600, 44, 'sympathetic nerves', 12, G, 'middle', 600))
    o.append(f'<path d="M610,254 C610,320 560,350 478,351" fill="none" stroke="{G}" stroke-width="2.2" marker-end="url(#ag)"/>')
    o.append(txt(622, 316, 'cardiac output', 12, G, 'start', 600))
    o.append(txt(622, 331, '× resistance', 12, G, 'start', 600))
    o.append(f'<path d="M244,351 C160,350 125,320 125,256" fill="none" stroke="{ACC}" stroke-width="2.2" marker-end="url(#aa)"/>')
    o.append(txt(112, 316, 'stretch of the', 12, ACC, 'end', 600))
    o.append(txt(112, 331, 'vessel wall', 12, ACC, 'end', 600))
    o.append(f'<path d="M125,154 C125,90 160,56 242,56" fill="none" stroke="{G}" stroke-width="2.2" marker-end="url(#ag)"/>')
    o.append(txt(112, 82, 'nerve', 12, G, 'end', 600))
    o.append(txt(112, 97, 'signals', 12, G, 'end', 600))
    # example in the middle
    for k, (l, w) in enumerate([('If the pressure rises:', 700), ('more parasympathetic,', None), ('less sympathetic activity', None),
                                 ('→ heart rate falls,', None), ('vessels dilate', None), ('→ pressure falls back', None)]):
        o.append(txt(365, 150 + 18 * k + (6 if k >= 3 else 0) + (6 if k >= 5 else 0), l, 12, G if k else ACC, 'middle', w,
                     italic=False))
    write('fig-3.svg', 740, 400, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
