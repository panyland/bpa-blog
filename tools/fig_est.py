"""Figure for 'Estimating aerobic fitness outside the laboratory'.
Run from the repo root: python3 tools/fig_est.py
  -> posts/estimating-aerobic-fitness-outside-the-laboratory/fig-1.svg
     Submaximal test, schematic: three stages (HR 110/125/140 bpm, VO2 20/25/30 ml/kg/min) on a straight line,
     extrapolated to the predicted max HR of a 45-year-old (220 - 45 = 175 bpm), with true max HR 165 or 185 bpm."""

DIR = 'posts/estimating-aerobic-fitness-outside-the-laboratory/'
ACC = '#3f8f7d'
ACCL = '#d2ebe5'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'

PTS = [(110, 20), (125, 25), (140, 30)]
SLOPE = 1 / 3
HRP, SD = 175, 10


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def vo2(hr):
    return PTS[0][1] + SLOPE * (hr - PTS[0][0])


def fig1():
    o = []
    X0, X1, top, bot = 80, 640, 30, 350
    X = lambda h: X0 + (h - 90) / (200 - 90) * (X1 - X0)
    Y = lambda v: bot - (v - 10) / (50 - 10) * (bot - top)
    lo, hi = HRP - SD, HRP + SD
    # uncertainty band in max HR and in the estimate
    o.append(f'<rect x="{X(lo):.1f}" y="{top}" width="{X(hi) - X(lo):.1f}" height="{bot - top}" fill="{ACCL}" opacity="0.7"/>')
    o.append(f'<rect x="{X0}" y="{Y(vo2(hi)):.1f}" width="{X(lo) - X0:.1f}" height="{Y(vo2(lo)) - Y(vo2(hi)):.1f}" '
             f'fill="{ACCL}" opacity="0.7"/>')
    for h in (lo, hi):
        o.append(line(X0, Y(vo2(h)), X(h), Y(vo2(h)), '#9bbfb6', 1.2, ' stroke-dasharray="3 3"'))
    o.append(line(X(HRP), top, X(HRP), bot, ACC, 1.6, ' stroke-dasharray="5 4"'))
    o.append(line(X0, Y(vo2(HRP)), X(HRP), Y(vo2(HRP)), ACC, 1.6, ' stroke-dasharray="5 4"'))
    # measured line and extrapolation
    o.append(line(X(100), Y(vo2(100)), X(140), Y(vo2(140)), G, 2.4))
    o.append(line(X(140), Y(vo2(140)), X(hi + 4), Y(vo2(hi + 4)), G, 2.2, ' stroke-dasharray="7 5"'))
    for h, v in PTS:
        o.append(f'<circle cx="{X(h):.1f}" cy="{Y(v):.1f}" r="6" fill="{ACC}"/>')
    o.append(txt(X(125) + 8, Y(25) + 24, 'measured stages', 12, ACC, 'start', 700))
    o.append(txt(X(150), Y(vo2(150)) - 14, 'extrapolated', 12, G, 'end', 700))
    o.append(txt(X(HRP), top - 10, 'predicted max HR 175 (220 − age)', 12, ACC, 'middle', 700))
    o.append(txt(X(lo) - 4, bot - 10, '165', 11, '#6f9c92', 'end', 700))
    o.append(txt(X(hi) + 4, bot - 10, '185', 11, '#6f9c92', 'start', 700))
    o.append(txt(X0 + 8, Y(vo2(hi)) - 6, f'{vo2(hi):.0f}', 11, '#6f9c92', 'start', 700))
    o.append(txt(X0 + 8, Y(vo2(HRP)) - 6, f'estimate {vo2(HRP):.0f} ml/kg/min', 12, ACC, 'start', 700))
    o.append(txt(X0 + 8, Y(vo2(lo)) + 16, f'{vo2(lo):.0f}', 11, '#6f9c92', 'start', 700))
    o.append(f'<rect x="{X0}" y="{top}" width="{X1 - X0}" height="{bot - top}" fill="none" stroke="{G}" stroke-width="1.6"/>')
    for v in range(10, 51, 10):
        o.append(line(X0 - 5, Y(v), X0, Y(v), G, 1.5))
        o.append(txt(X0 - 9, Y(v) + 4, str(v), 12, G, 'end'))
    o.append(txt(X0 - 42, (top + bot) / 2, 'oxygen uptake (ml/kg/min)', 12, G, 'middle', 700, rot=-90))
    for h in range(100, 201, 20):
        o.append(line(X(h), bot, X(h), bot + 5, G, 1.5))
        o.append(txt(X(h), bot + 20, str(h), 12, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 40, 'heart rate (bpm)', 12, G, 'middle', 700))
    w, h = 700, bot + 52
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n' + '\n'.join(o) + '\n</svg>\n')
    open(DIR + 'fig-1.svg', 'w').write(svg)
    print(DIR + 'fig-1.svg', f'estimates {vo2(lo):.1f} / {vo2(HRP):.1f} / {vo2(hi):.1f}')


if __name__ == '__main__':
    fig1()
