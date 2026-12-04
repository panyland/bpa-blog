"""Figures for Part 8 nutrition posts.
Run from the repo root: python3 tools/fig_nutrition.py
  -> energy-and-macronutrient-needs-of-athletes/fig-1.svg  Energy availability of the example runner (FFM 67.5 kg,
                one-hour run 890 kcal): intake 3900 kcal -> EA 44.6, intake 2900 kcal -> EA 29.8 kcal/kg FFM/day
  -> protein-and-muscle-protein-synthesis/fig-1.svg  Schematic MPS and MPB over a day: meals at 7.5, 12, 17, 20.5 h,
                training 15.5-16.5 h. MPS = 1 + meal responses (amplitude 1.0, x1.6 after training, decaying over 24 h)
                + 0.3 after training; MPB = 1.15 - 0.12 per meal response + 0.25 after training (decay 3 h)"""

DIR = 'posts/energy-and-macronutrient-needs-of-athletes/'
DIR2 = 'posts/protein-and-muscle-protein-synthesis/'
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


if __name__ == '__main__':
    fig1()
    protein_fig1()
