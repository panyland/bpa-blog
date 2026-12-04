"""Figures for Part 8 nutrition posts.
Run from the repo root: python3 tools/fig_nutrition.py
  -> energy-and-macronutrient-needs-of-athletes/fig-1.svg  Energy availability of the example runner (FFM 67.5 kg,
                one-hour run 890 kcal): intake 3900 kcal -> EA 44.6, intake 2900 kcal -> EA 29.8 kcal/kg FFM/day"""

DIR = 'posts/energy-and-macronutrient-needs-of-athletes/'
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


if __name__ == '__main__':
    fig1()
