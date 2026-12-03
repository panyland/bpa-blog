"""Figures for 'How the electrocardiogram works'.
Run from the repo root: python3 tools/fig_ecg.py
  -> posts/how-the-electrocardiogram-works/fig-1.svg  (conduction system of the heart, schematic frontal section)
  -> posts/how-the-electrocardiogram-works/fig-2.svg  (one ECG cycle, lead II, synthetic: sum of Gaussians,
     RR 0.8 s = 75 beats/min; labelled waves and intervals on ECG paper)
  -> posts/how-the-electrocardiogram-works/fig-3.svg  (electrode placement: Einthoven's triangle, V1-V6,
     electrical axis)"""
import math

DIR = 'posts/how-the-electrocardiogram-works/'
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


def line(x1, y1, x2, y2, col=G, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def label(o, x, y, lines, lx, ly, anchor, col=G):
    """Text block at (x, y) with a leader line to the point (lx, ly)."""
    ex = x + (6 if anchor == 'start' else -6)
    o.append(line(ex, y - 4, lx, ly, '#999', 1.2))
    for k, (s, w) in enumerate(lines):
        o.append(txt(x + (10 if anchor == 'start' else -10), y + 16 * k, s, 13 if k == 0 else 12,
                     col if k == 0 else '#777', anchor, w))


def fig1():
    o = []
    dx = 30
    # heart outline (frontal section, patient's right on the viewer's left)
    o.append(f'<path transform="translate({dx},0)" d="M350,105 C300,80 225,100 222,170 C218,240 230,300 280,370 '
             f'C320,420 360,460 385,470 C430,430 495,360 505,280 C512,200 500,120 440,100 C400,88 370,95 350,105 Z" '
             f'fill="none" stroke="{G}" stroke-width="2.4"/>')
    # fibrous ring between atria and ventricles, septa
    o.append(line(224 + dx, 228, 508 + dx, 228, '#999', 2, ' stroke-dasharray="7 5"'))
    o.append(line(350 + dx, 106, 352 + dx, 222, G, 1.8))
    o.append(f'<path d="M{365 + dx},234 C{360 + dx},320 {372 + dx},410 {385 + dx},466" fill="none" stroke="{G}" stroke-width="1.8"/>')
    o.append(txt(285 + dx, 175, 'RA', 13, '#999', 'middle', 600))
    o.append(txt(430 + dx, 175, 'LA', 13, '#999', 'middle', 600))
    o.append(txt(312 + dx, 268, 'RV', 13, '#999', 'middle', 600))
    o.append(txt(445 + dx, 290, 'LV', 13, '#999', 'middle', 600))
    # spread through the atria
    for x2, y2 in [(335, 205), (300, 210), (440, 140)]:
        o.append(f'<path d="M{262 + dx},{142} Q{(262 + x2) / 2 + dx},{(142 + y2) / 2 - 18} {x2 + dx},{y2}" fill="none" '
                 f'stroke="{ACC}" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#aa)"/>')
    # His bundle and bundle branches
    o.append(f'<path d="M{345 + dx},214 L{360 + dx},250" stroke="{ACC}" stroke-width="4" fill="none"/>')
    rb = [(357, 250), (349, 330), (358, 420), (320, 415), (275, 360), (250, 300)]
    lb = [(362, 250), (378, 330), (388, 432), (430, 405), (470, 345), (490, 280)]
    for b in (rb, lb):
        o.append(f'<path d="{path([(x + dx, y) for x, y in b])}" stroke="{ACC}" stroke-width="3" fill="none" '
                 f'stroke-linejoin="round"/>')
    # Purkinje fibres: short twigs off the branches
    twigs = [(349, 330, 325, 345), (358, 420, 340, 395), (320, 415, 315, 390), (275, 360, 295, 345),
             (250, 300, 272, 295), (378, 330, 400, 345), (388, 432, 405, 405), (430, 405, 425, 380),
             (470, 345, 448, 340), (490, 280, 466, 280), (300, 392, 312, 372), (452, 378, 440, 360)]
    for x1, y1, x2, y2 in twigs:
        o.append(line(x1 + dx, y1, x2 + dx, y2, ACC, 1.6))
    # nodes
    o.append(f'<circle cx="{262 + dx}" cy="142" r="8" fill="{ACC}"/>')
    o.append(f'<circle cx="{343 + dx}" cy="212" r="7" fill="{ACC}"/>')
    # labels
    label(o, 210, 70, [('Sinoatrial node', 700), ('pacemaker, starts each beat', None)], 258 + dx, 134, 'end', ACC)
    label(o, 210, 200, [('Atrioventricular node', 700), ('slow, delays the signal', None), ('by about 0.1 s', None)],
          336 + dx, 212, 'end', ACC)
    label(o, 210, 300, [('Right bundle branch', 700)], 352 + dx, 300, 'end', ACC)
    label(o, 210, 420, [('Purkinje fibres', 700), ('2 to 4 m/s', None)], 300 + dx, 395, 'end', ACC)
    label(o, 590, 70, [('Atria', 700), ('signal spreads at about 1 m/s', None)], 445 + dx, 132, 'start')
    label(o, 590, 200, [('Non-conducting ring', 700), ('between atria and ventricles', None)], 500 + dx, 228, 'start')
    label(o, 590, 270, [('Bundle of His', 700)], 356 + dx, 240, 'start', ACC)
    label(o, 590, 340, [('Left bundle branch', 700)], 382 + dx, 360, 'start', ACC)
    label(o, 590, 430, [('Ventricles', 700), ('activated from the tip', None), ('of the heart upwards', None)],
          470 + dx, 380, 'start')
    write('fig-1.svg', 800, 500, '\n'.join(o) + '\n')


def ecg(t):
    """Synthetic lead II, mV. Waves: (centre s, amplitude mV, sd s); beat repeats every 0.8 s."""
    waves = [(0.10, 0.15, 0.025), (0.222, -0.10, 0.008), (0.25, 1.20, 0.010), (0.275, -0.25, 0.010),
             (0.50, 0.30, 0.045)]
    v = 0
    for beat in (-0.8, 0, 0.8):
        for c, a, s in waves:
            v += a * math.exp(-((t - c - beat) ** 2) / (2 * s * s))
    return v


def fig2():
    o = []
    T0, T1 = 0.0, 1.16
    X0, PX = 40, 560          # px per second
    Y0, PY = 250, 150         # baseline, px per mV
    X = lambda t: X0 + (t - T0) * PX
    Y = lambda v: Y0 - v * PY
    top, bot = Y(1.35), Y(-0.45)
    # ECG paper: small squares 0.04 s / 0.1 mV, large 0.2 s / 0.5 mV
    k = 0
    while T0 + k * 0.04 <= T1 + 1e-9:
        x = X(T0 + k * 0.04)
        o.append(line(x, top, x, bot, '#e9b8cc' if k % 5 == 0 else '#f6e1ea', 1.1 if k % 5 == 0 else 0.8))
        k += 1
    for j in range(-4, 14):
        y = Y(j * 0.1)
        o.append(line(X(T0), y, X(T1), y, '#e9b8cc' if j % 5 == 0 else '#f6e1ea', 1.1 if j % 5 == 0 else 0.8))
    ts = [T0 + i * 0.002 for i in range(int((T1 - T0) / 0.002) + 1)]
    o.append(f'<path d="{path([(X(t), Y(ecg(t))) for t in ts])}" fill="none" stroke="{G}" stroke-width="2.4" '
             f'stroke-linejoin="round"/>')
    # wave labels
    for s, t, v in [('P', 0.10, 0.27), ('Q', 0.215, -0.24), ('R', 0.25, 1.27), ('S', 0.285, -0.40), ('T', 0.50, 0.43)]:
        o.append(txt(X(t), Y(v), s, 15, ACC, 'middle', 700))
    # intervals below the trace
    def bracket(t1, t2, y, s, col=G):
        o.append(line(X(t1), y, X(t2), y, col, 1.8))
        for t in (t1, t2):
            o.append(line(X(t), y - 6, X(t), y + 6, col, 1.8))
        o.append(txt((X(t1) + X(t2)) / 2, y + 20, s, 12, col, 'middle', 600))
    bracket(0.05, 0.21, bot + 26, 'PR interval')
    bracket(0.21, 0.30, bot + 72, 'QRS')
    bracket(0.30, 0.43, bot + 26, 'ST segment')
    bracket(0.21, 0.61, bot + 118, 'QT interval')
    bracket(0.25, 1.05, top - 22, 'RR interval = 0.8 s → 75 beats/min', ACC)
    for t in (0.05, 0.21, 0.30, 0.43, 0.61):
        o.append(line(X(t), Y(ecg(t)), X(t), bot + 20, '#aaa', 1, ' stroke-dasharray="3 3"'))
    # what each part means
    o.append(txt(X(0.80), bot + 30, 'P: atria depolarise', 12, G))
    o.append(txt(X(0.80), bot + 48, 'QRS: ventricles depolarise', 12, G))
    o.append(txt(X(0.80), bot + 66, 'T: ventricles repolarise', 12, G))
    o.append(txt(X(0.80), bot + 92, 'small square 0.04 s, 0.1 mV', 11, '#777'))
    o.append(txt(X(0.80), bot + 108, 'large square 0.2 s, 0.5 mV', 11, '#777'))
    write('fig-2.svg', 700, int(bot + 150), '\n'.join(o) + '\n')


def fig3():
    o = []
    # torso outline
    o.append(f'<path d="M305,30 L305,72 C260,80 205,86 185,112 C175,200 180,330 195,480 M395,30 L395,72 '
             f'C440,80 495,86 515,112 C525,200 520,330 505,480" fill="none" stroke="{G}" stroke-width="2.4"/>')
    o.append(f'<path d="M350,140 L350,300" stroke="#bbb" stroke-width="1.5"/>')  # sternum
    # heart and electrical axis
    o.append(f'<path transform="translate(372,262) rotate(-35) scale(0.38) translate(-365,-285)" d="M350,105 '
             f'C300,80 225,100 222,170 C218,240 230,300 280,370 C320,420 360,460 385,470 C430,430 495,360 505,280 '
             f'C512,200 500,120 440,100 C400,88 370,95 350,105 Z" fill="{ACCL}" stroke="{ACC}" stroke-width="5"/>')
    ax0, ay0, ang, L = 340, 215, math.radians(60), 120
    o.append(f'<path d="M{ax0},{ay0} L{ax0 + L * math.cos(ang):.1f},{ay0 + L * math.sin(ang):.1f}" stroke="{ACC}" '
             f'stroke-width="3.5" marker-end="url(#aa)"/>')
    o.append(line(288, 214, 352, 236, '#999', 1.2))
    o.append(txt(284, 210, 'electrical', 12, ACC, 'end', 700))
    o.append(txt(284, 225, 'axis', 12, ACC, 'end', 700))
    # limb electrodes and Einthoven's triangle
    RA, LA, LL, RL = (232, 130), (468, 130), (462, 440), (238, 440)
    for (a, b), s, lx, ly, anc in [((RA, LA), 'I', 350, 112, 'middle'), ((RA, LL), 'II', 378, 360, 'end'),
                                   ((LA, LL), 'III', 478, 205, 'start')]:
        f = 0.80
        x2, y2 = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        x1, y1 = a[0] + (b[0] - a[0]) * 0.07, a[1] + (b[1] - a[1]) * 0.07
        o.append(line(a[0], a[1], b[0], b[1], G, 1.6, ' stroke-dasharray="6 4"'))
        o.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
        o.append(txt(lx, ly, s, 16, G, anc, 700))
    for (x, y), s, dyl in [(RA, 'RA', -16), (LA, 'LA', -16), (LL, 'LL', 30), (RL, 'RL (ground)', 30)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{G}" stroke-width="2.4"/>')
        o.append(txt(x, y + dyl, s, 13, G if s != 'RL (ground)' else '#777', 'middle', 700))
    # chest electrodes
    V = [(334, 238), (366, 238), (384, 262), (404, 286), (440, 288), (476, 290)]
    for k, (x, y) in enumerate(V):
        o.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{ACC}" stroke="#fff" stroke-width="1.5"/>')
        o.append(txt(x, y - 11, f'V{k + 1}', 11, ACC, 'middle', 700))
    # notes
    o.append(txt(560, 120, 'Limb leads', 13, G, 'start', 700))
    o.append(txt(560, 138, 'I: LA relative to RA', 12, '#777'))
    o.append(txt(560, 154, 'II: LL relative to RA', 12, '#777'))
    o.append(txt(560, 170, 'III: LL relative to LA', 12, '#777'))
    o.append(txt(560, 230, 'Chest leads', 13, ACC, 'start', 700))
    o.append(txt(560, 248, 'V1 to V6 in a curve from', 12, '#777'))
    o.append(txt(560, 264, 'the right of the breastbone', 12, '#777'))
    o.append(txt(560, 280, 'to the left side of the chest', 12, '#777'))
    o.append(txt(560, 360, 'Limb electrodes shown on', 12, '#777'))
    o.append(txt(560, 376, 'the torso, as in an', 12, '#777'))
    o.append(txt(560, 392, 'exercise test', 12, '#777'))
    write('fig-3.svg', 760, 490, '\n'.join(o) + '\n')


if __name__ == '__main__':
    fig1()
    fig2()
    fig3()
