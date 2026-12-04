"""Figures for 'Fatigue: central and peripheral'.
Run from the repo root: python3 tools/fig_fatigue.py
  -> fig-1.svg  Simplified path from the brain to the muscle with numbered sites of fatigue (schematic)
  -> fig-2.svg  Interpolated twitch before and after fatiguing exercise (schematic):
                before MVC 700 N, superimposed 24 N, resting 200 N (VA 88 %);
                after: muscle capacity -30 % (resting twitch 140 N), VA 80 % -> MVC 445 N, superimposed 28 N"""
import math

DIR = 'posts/fatigue-central-and-peripheral/'
ACC = '#6e9a4f'
ACCL = '#e1eed6'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'


def txt(x, y, s, size=13, col=G, anchor='start', weight=None, rot=None):
    w = f' font-weight="{weight}"' if weight else ''
    r = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}{r}>{s}</text>'


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def num(o, x, y, n):
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{ACC}"/>')
    o.append(txt(x, y + 4.5, str(n), 12, '#fff', 'middle', 700))


def fig1():
    o = []
    # central / peripheral split
    xs = 430
    o.append(line(xs, 40, xs, 440, '#999', 1.2, ' stroke-dasharray="5 5"'))
    o.append(txt(xs - 14, 30, 'central', 14, G, 'end', 700))
    o.append(txt(xs + 14, 30, 'peripheral', 14, G, 'start', 700))
    # brain
    bx, by = 115, 105
    o.append(f'<path d="M{bx - 85},{by + 15} C{bx - 95},{by - 40} {bx - 40},{by - 65} {bx},{by - 58} '
             f'C{bx + 45},{by - 68} {bx + 95},{by - 35} {bx + 82},{by + 18} C{bx + 75},{by + 50} {bx + 30},{by + 52} {bx + 10},{by + 45} '
             f'C{bx - 20},{by + 55} {bx - 75},{by + 50} {bx - 85},{by + 15} z" fill="#fafafa" stroke="{G}" stroke-width="2"/>')
    for d in (f'M{bx - 55},{by - 25} q15,15 0,30', f'M{bx - 20},{by - 45} q10,25 -5,45', f'M{bx + 25},{by - 40} q-12,22 4,42',
              f'M{bx + 55},{by - 20} q-10,18 6,32'):
        o.append(f'<path d="{d}" fill="none" stroke="#999" stroke-width="1.4"/>')
    o.append(f'<ellipse cx="{bx + 2}" cy="{by - 48}" rx="22" ry="8" fill="{ACCL}" stroke="{ACC}" stroke-width="1.4"/>')
    num(o, bx + 2, by - 76, 1)
    # spinal cord
    cx, ct, cb = 115, 175, 410
    o.append(f'<rect x="{cx - 24}" y="{ct}" width="48" height="{cb - ct}" rx="22" fill="#fafafa" stroke="{G}" stroke-width="2"/>')
    o.append(f'<path d="M{cx - 8},{ct + 50} q8,-6 16,0 q-8,10 -16,0" fill="none" stroke="#bbb" stroke-width="1.2"/>')
    # upper motor neuron: cortex -> spinal cord
    my = 270
    o.append(f'<path d="M{bx + 2},{by - 40} C{bx + 5},{by} {cx - 8},{ct - 20} {cx - 8},{my - 12}" fill="none" stroke="{G}" stroke-width="2"/>')
    # motor neuron cell body
    o.append(f'<path d="M{cx - 9},{my - 9} L{cx + 11},{my} L{cx - 9},{my + 9} z" fill="{G}"/>')
    num(o, cx - 48, my, 2)
    o.append(txt(cx - 48, my + 28, 'spinal', 11, G, 'middle', 700))
    o.append(txt(cx - 48, my + 42, 'cord', 11, G, 'middle', 700))
    # motor nerve to the muscle
    fx0, fx1, fy0, fy1 = 470, 680, 300, 400
    nx = 520
    o.append(f'<path d="M{cx + 11},{my} L{nx - 30},{my} Q{nx},{my} {nx},{fy0 - 12}" fill="none" stroke="{G}" stroke-width="2.2"/>')
    o.append(txt((cx + nx) / 2 - 20, my - 10, 'motor nerve', 12, G, 'middle', 700))
    # muscle fibre
    o.append(f'<rect x="{fx0}" y="{fy0}" width="{fx1 - fx0}" height="{fy1 - fy0}" rx="18" fill="#fafafa" stroke="{G}" stroke-width="2"/>')
    for x in range(fx0 + 16, fx1 - 10, 12):
        o.append(line(x, fy0 + 30, x, fy1 - 8, '#d0d0d0', 1))
    # SR band and T-tubules
    o.append(f'<rect x="{fx0 + 12}" y="{fy0 + 14}" width="{fx1 - fx0 - 24}" height="12" rx="6" fill="{ACCL}" stroke="{ACC}" stroke-width="1.2"/>')
    for x in (575, 635):
        o.append(line(x, fy0, x, fy0 + 70, G, 2))
    # neuromuscular junction
    o.append(f'<path d="M{nx},{fy0 - 12} l-10,10 M{nx},{fy0 - 12} l0,11 M{nx},{fy0 - 12} l10,10" stroke="{G}" stroke-width="2.2" fill="none"/>')
    num(o, nx - 30, fy0 - 26, 3)
    num(o, 575, fy0 - 26, 4)
    num(o, fx1 - 24, fy0 + 20, 5)
    num(o, 520, fy0 + 66, 6)
    # feedback
    o.append(f'<path d="M{fx0 + 40},{fy1} L{fx0 + 40},{fy1 + 28} L{cx + 40},{fy1 + 28} Q{cx + 30},{fy1 + 28} {cx + 30},{fy1 - 30} '
             f'L{cx + 30},{my + 20}" fill="none" stroke="{ACC}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    o.append(f'<path d="M{cx + 30},{my + 12} l-5,10 h10 z" fill="{ACC}"/>')
    o.append(txt((cx + fx0) / 2 + 30, fy1 + 22, 'feedback from the fatigued muscle', 12, ACC, 'middle', 700))
    # legend
    lx, ly = 225, 70
    items = ((1, 'motor cortex: less drive', 'from the brain'),
             (2, 'spinal cord: less excitable motor', 'neurons, inhibited by feedback'),)
    for k, (n, a, b) in enumerate(items):
        y = ly + k * 50
        num(o, lx, y, n)
        o.append(txt(lx + 18, y + 4, a, 12, G))
        o.append(txt(lx + 18, y + 19, b, 12, G))
    lx = 470
    items = ((3, 'neuromuscular junction:', 'rarely fails'),
             (4, 'action potential: K⁺ builds', 'up in the T-tubules'),
             (5, 'Ca²⁺ release from the SR:', 'phosphate, Mg²⁺, low glycogen'),
             (6, 'cross-bridges: phosphate', 'and H⁺ reduce the force'))
    for k, (n, a, b) in enumerate(items):
        y = ly - 10 + k * 46
        num(o, lx, y, n)
        o.append(txt(lx + 18, y + 4, a, 12, G))
        o.append(txt(lx + 18, y + 19, b, 12, G))
    write('fig-1.svg', 700, 450, '\n'.join(o) + '\n')


def twitch(t, a, tp=0.09):
    return a * (t / tp) * math.exp(1 - t / tp) if t > 0 else 0.0


T_ON, T_OFF, T_SUP, T_REST = 1.0, 4.6, 3.2, 6.2


def force(t, mvc, sup, rest):
    f = 0.0
    if t > T_ON:
        f = mvc * (1 - math.exp(-(t - T_ON) / 0.25))
        f -= mvc / 700 * 12 * max(0.0, t - T_ON - 1.2)
    if t > T_OFF:
        f *= math.exp(-(t - T_OFF) / 0.15)
    return f + twitch(t - T_SUP, sup) + twitch(t - T_REST, rest)


def panel(o, X0, X1, top, bot, mvc, sup, rest, title, yaxis):
    X = lambda t: X0 + t / 8 * (X1 - X0)
    Y = lambda f: bot - f / 800 * (bot - top)
    F = lambda t: force(t, mvc, sup, rest)
    ts = [i * 8 / 3000 for i in range(3001)]
    o.append(f'<path d="{path([(X(t), Y(F(t))) for t in ts])}" fill="none" stroke="{G}" stroke-width="2.2"/>')
    for t_ in (T_SUP, T_REST):
        x = X(t_)
        o.append(line(x, bot, x, Y(F(t_)) + 6, ACC, 1.2, ' stroke-dasharray="4 4"'))
        o.append(f'<path d="M{x:.1f},{bot - 2} l-4,-9 h8 z" fill="{ACC}"/>')
    # superimposed twitch label
    xs = X(T_SUP + 0.09)
    o.append(txt(xs + 4, Y(F(T_SUP + 0.09)) - 12, f'{sup} N', 12, ACC, 'start', 700))
    xr = X(T_REST + 0.09)
    o.append(line(xr + 12, Y(0), xr + 12, Y(rest), ACC, 1.5))
    o.append(line(xr + 8, Y(rest), xr + 16, Y(rest), ACC, 1.5))
    o.append(txt(xr + 18, Y(rest) + 4, f'{rest} N', 12, ACC, 'start', 700))
    o.append(txt(X(2.0), Y(F(2.0)) - 12, f'MVC {mvc} N', 12, G, 'middle', 700))
    va = (1 - sup / rest) * 100
    o.append(txt((X0 + X1) / 2, top - 30, title, 14, G, 'middle', 700))
    o.append(txt((X0 + X1) / 2, top - 12, f'voluntary activation {va:.0f} %', 12, G, 'middle'))
    o.append(line(X0, bot, X1, bot, G, 1.6))
    o.append(line(X0, top, X0, bot, G, 1.6))
    for t in range(0, 9, 2):
        o.append(line(X(t), bot, X(t), bot + 5, G, 1.4))
        o.append(txt(X(t), bot + 20, str(t), 11, G, 'middle'))
    o.append(txt((X0 + X1) / 2, bot + 38, 'time (s)', 12, G, 'middle', 700))
    for f in range(0, 801, 200):
        o.append(line(X0 - 5, Y(f), X0, Y(f), G, 1.4))
        if yaxis:
            o.append(txt(X0 - 9, Y(f) + 4, str(f), 11, G, 'end'))
    if yaxis:
        o.append(txt(X0 - 45, (top + bot) / 2, 'force (N)', 12, G, 'middle', 700, rot=-90))


def fig2():
    o = []
    panel(o, 75, 355, 70, 320, 700, 24, 200, 'before', True)
    panel(o, 400, 680, 70, 320, 445, 28, 140, 'after fatiguing exercise', False)
    write('fig-2.svg', 700, 375, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
