"""Figures for 'Motor units and how force is graded'.
Run from the repo root: python3 tools/fig_mu.py
  -> posts/motor-units-and-how-force-is-graded/fig-1.svg  (two motor units, scattered fibres)
  -> posts/motor-units-and-how-force-is-graded/fig-2.svg  (recruitment and rate coding during a force ramp)
  -> posts/motor-units-and-how-force-is-graded/fig-3.svg  (twitch, summation, tetanus, force–frequency curve)
Schematic model: twitch f(t) = (t/tp)·exp(1 − t/tp); linear sum L of twitches,
force = L²/(L² + 4) (twitch ≈ 0.2 of tetanus, S-shaped force–frequency)."""
import math
import random

DIR = 'posts/motor-units-and-how-force-is-graded/'
ACC = '#8a73b8'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>')


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


# ---------------- Figure 1: motor units ----------------
def fig1():
    W, H = 780, 395
    out = []
    # spinal cord cross-section with butterfly grey matter
    cx, cy = 120, 200
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="85" ry="68" fill="none" stroke="{G}" stroke-width="2.5"/>')
    grey = (f'M{cx},{cy-14} C{cx-10},{cy-40} {cx-30},{cy-58} {cx-42},{cy-50} C{cx-50},{cy-42} {cx-30},{cy-22} {cx-28},{cy-6} '
            f'C{cx-40},{cy+10} {cx-62},{cy+26} {cx-56},{cy+44} C{cx-48},{cy+58} {cx-22},{cy+40} {cx},{cy+16} '
            f'C{cx+22},{cy+40} {cx+48},{cy+58} {cx+56},{cy+44} C{cx+62},{cy+26} {cx+40},{cy+10} {cx+28},{cy-6} '
            f'C{cx+30},{cy-22} {cx+50},{cy-42} {cx+42},{cy-50} C{cx+30},{cy-58} {cx+10},{cy-40} {cx},{cy-14} z')
    out.append(f'<path d="{grey}" fill="#eee" stroke="#999" stroke-width="1.5"/>')
    out.append(f'<circle cx="{cx}" cy="{cy+2}" r="3" fill="#999"/>')
    # motor neuron somas in the ventral horn (right side, bottom)
    sS = (cx + 36, cy + 30)   # small
    sL = (cx + 50, cy + 44)   # large
    # muscle fibres
    mx0, mx1 = 360, 740
    ys = [70 + 13 * i for i in range(22)]
    small = [3, 11, 18]
    large = [0, 2, 5, 7, 9, 13, 15, 17, 20, 21]
    out.append(f'<rect x="{mx0-10}" y="{ys[0]-14}" width="{mx1-mx0+20}" height="{ys[-1]-ys[0]+28}" rx="22" '
               f'fill="none" stroke="#999" stroke-width="1.5"/>')
    for i, y in enumerate(ys):
        if i in small:
            col, sw = ACC, 5
        elif i in large:
            col, sw = G, 5
        else:
            col, sw = '#d6d6d6', 5
        out.append(f'<line x1="{mx0+6}" y1="{y}" x2="{mx1-6}" y2="{y}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>')
    rnd = random.Random(3)

    def unit(soma, r, fibres, col, by, bx):
        s = []
        # axon from soma out of the cord to a branch point
        s.append(f'<path d="M{soma[0]},{soma[1]} C{soma[0]+60},{soma[1]+30} {bx-120},{by} {bx},{by}" '
                 f'fill="none" stroke="{col}" stroke-width="2.5"/>')
        for i in fibres:
            y = ys[i]
            x = rnd.uniform(470, 630)
            s.append(f'<path d="M{bx},{by} C{bx+40},{by} {x-50},{y} {x},{y}" fill="none" stroke="{col}" stroke-width="1.8"/>')
            s.append(f'<ellipse cx="{x:.1f}" cy="{y}" rx="5" ry="4" fill="{col}" stroke="#fff" stroke-width="1"/>')
        s.append(f'<circle cx="{soma[0]}" cy="{soma[1]}" r="{r}" fill="{col}" stroke="#fff" stroke-width="1.5"/>')
        return s

    out += unit(sL, 9, large, G, 250, 330)
    out += unit(sS, 5, small, ACC, 205, 330)
    t = f'<g {FONT} font-size="14" fill="{G}">'
    t += f'<text x="{cx}" y="{cy-82}" text-anchor="middle" font-weight="600">Spinal cord</text>'
    t += f'<text x="{cx}" y="{cy+92}" text-anchor="middle" font-size="13">motor neurons in the ventral horn</text>'
    t += f'<text x="{(mx0+mx1)/2}" y="{ys[0]-24}" text-anchor="middle" font-weight="600">Muscle</text>'
    t += f'<text x="{mx1}" y="{ys[-1]+40}" text-anchor="end" font-size="13" fill="#888">grey fibres belong to other motor units</text>'
    t += '</g>'
    t += (f'<g {FONT} font-size="13" font-weight="600">'
          f'<text x="20" y="320" fill="{ACC}">small motor unit: 3 fibres</text>'
          f'<text x="20" y="340" fill="{G}">large motor unit: 10 fibres</text></g>')
    write('fig-1.svg', W, H, '\n'.join(out) + '\n' + t + '\n')


# ---------------- Figure 2: recruitment ----------------
def force_ramp(t):
    if t < 1:
        return 0.0
    if t < 4.5:
        return (t - 1) / 3.5
    if t < 6:
        return 1.0
    if t < 9.5:
        return 1 - (t - 6) / 3.5
    return 0.0


def fig2():
    W, H = 760, 470
    X0, X1 = 150, 720
    T = 10.5
    X = lambda t: X0 + (X1 - X0) * t / T
    FY0, FY1 = 150, 50        # force panel (bottom, top)
    Fy = lambda f: FY0 - (FY0 - FY1) * f
    thr = [0.03, 0.15, 0.32, 0.52, 0.72]
    names = ['MU 1 (small)', 'MU 2', 'MU 3', 'MU 4', 'MU 5 (large)']
    out = []
    # force trace
    pts = [(X(i * 0.02), Fy(force_ramp(i * 0.02))) for i in range(int(T / 0.02) + 1)]
    for th in thr:
        out.append(f'<line x1="{X0}" y1="{Fy(th):.1f}" x2="{X1}" y2="{Fy(th):.1f}" stroke="{ACC}" stroke-width="1" stroke-dasharray="3 4" stroke-opacity="0.6"/>')
    out.append(f'<path d="{path(pts)}" fill="none" stroke="{G}" stroke-width="3" stroke-linejoin="round"/>')
    out.append(f'<line x1="{X0}" y1="{FY0}" x2="{X0}" y2="{FY1-18}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    out.append(f'<line x1="{X0}" y1="{FY0}" x2="{X1+8}" y2="{FY0}" stroke="{G}" stroke-width="2"/>')
    # spike trains
    rnd = random.Random(7)
    row0, dy = 200, 52
    for k, th in enumerate(thr):
        y = row0 + dy * (len(thr) - 1 - k)     # MU 1 at bottom
        hgt = 10 + 5 * k                        # larger unit, larger potential
        out.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="#ddd" stroke-width="1"/>')
        t, phase = 0.0, 0.0
        ticks = []
        while t < T:
            f = force_ramp(t)
            if f > th:
                rate = 7 + 15 * (f - th) / (1 - th + 1e-9)
                phase += rate * 0.001
                if phase >= 1:
                    phase -= 1 + rnd.uniform(-0.15, 0.15)
                    ticks.append(t)
            else:
                phase = rnd.uniform(0.6, 0.95)
            t += 0.001
        col = ACC if k == 0 else G
        out.append(''.join(f'<line x1="{X(s):.1f}" y1="{y}" x2="{X(s):.1f}" y2="{y-hgt}" stroke="{col}" stroke-width="1.4"/>' for s in ticks))
        out.append(f'<text x="{X0-12}" y="{y-3}" text-anchor="end" {FONT} font-size="13" fill="{col}">{names[k]}</text>')
    yb = row0 + dy * (len(thr) - 1) + 20
    out.append(f'<line x1="{X0}" y1="{yb}" x2="{X1+8}" y2="{yb}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    t = f'<g {FONT} font-size="14" fill="{G}">'
    t += f'<text x="{X0-12}" y="{FY1+4}" text-anchor="end" font-weight="600">Force</text>'
    t += f'<text x="{X1-4}" y="{Fy(thr[4])-6:.1f}" text-anchor="end" font-size="12" fill="{ACC}">recruitment thresholds</text>'
    t += f'<text x="{X1+8}" y="{yb+22}" text-anchor="end">Time</text>'
    t += f'<text x="{X(2.7):.1f}" y="{FY1-14}" text-anchor="middle" font-size="13">force rises: units join in order of size</text>'
    t += f'<text x="{X(7.8):.1f}" y="{FY1-14}" text-anchor="middle" font-size="13">force falls: largest drop out first</text>'
    t += '</g>'
    write('fig-2.svg', W, H, '\n'.join(out) + '\n' + t + '\n')


# ---------------- Figure 3: summation and force–frequency ----------------
TP = 0.05      # twitch time to peak (s)


def lin(t, spikes):
    s = 0.0
    for t0 in spikes:
        if t > t0:
            u = (t - t0) / TP
            s += u * math.exp(1 - u)
    return s


def F(L):
    return L * L / (L * L + 4)


def fig3():
    W, H = 820, 315
    out = []
    PB, PT = 240, 70          # panel bottom/top for force
    Fy = lambda f: PB - (PB - PT) * f
    dur = 0.5
    panels = [(None, 'single twitch'), (8, '8 Hz'), (20, '20 Hz'), (50, '50 Hz')]
    pw, gap, x0 = 100, 22, 70
    for i, (freq, lab) in enumerate(panels):
        px = x0 + i * (pw + gap)
        Xp = lambda t: px + pw * t / dur
        spikes = [0.03] if freq is None else [0.03 + k / freq for k in range(int((0.33) * freq) + 1)]
        pts = [(Xp(j * 0.002), Fy(F(lin(j * 0.002, spikes)))) for j in range(int(dur / 0.002) + 1)]
        out.append(f'<line x1="{px}" y1="{PB}" x2="{px+pw}" y2="{PB}" stroke="{G}" stroke-width="2"/>')
        out.append(f'<path d="{path(pts)}" fill="none" stroke="{G}" stroke-width="2.8" stroke-linejoin="round"/>')
        out.append(''.join(f'<line x1="{Xp(s):.1f}" y1="{PB+10}" x2="{Xp(s):.1f}" y2="{PB+22}" stroke="{ACC}" stroke-width="1.6"/>' for s in spikes))
        out.append(f'<text x="{px+pw/2}" y="{PB+44}" text-anchor="middle" {FONT} font-size="13" fill="{G}">{lab}</text>')
    sub = ['twitch', 'summation', 'unfused tetanus', 'fused tetanus']
    for i, s in enumerate(sub):
        px = x0 + i * (pw + gap)
        out.append(f'<text x="{px+pw/2}" y="{PB+62}" text-anchor="middle" {FONT} font-size="12" fill="#888">{s}</text>')
    out.append(f'<line x1="{x0-12}" y1="{PB}" x2="{x0-12}" y2="{PT-20}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    out.append(f'<text x="{x0-22}" y="{(PB+PT)/2}" text-anchor="middle" {FONT} font-size="14" fill="{G}" transform="rotate(-90 {x0-22} {(PB+PT)/2})">Force</text>')
    out.append(f'<text x="{x0+2*(pw+gap)-gap/2}" y="{PT-30}" text-anchor="middle" {FONT} font-size="14" font-weight="600" fill="{G}">One motor unit, 0.5 s at each firing rate</text>')
    out.append(f'<text x="{x0-14}" y="{PB+20}" text-anchor="end" {FONT} font-size="12" fill="{ACC}">impulses</text>')

    # force–frequency curve
    cx0, cx1 = 590, 790
    fmax = 80
    Xc = lambda f: cx0 + (cx1 - cx0) * f / fmax

    def steady(freq):
        spikes = [k / freq for k in range(int(2.0 * freq) + 1)]
        ts = [1.5 + j / (200 * freq) for j in range(200)]   # one full period
        return sum(F(lin(t, spikes)) for t in ts) / len(ts)

    curve = [(Xc(f), Fy(steady(f))) for f in [0.5 * k for k in range(6, 2 * fmax + 1)]]
    out.append(f'<line x1="{cx0}" y1="{PB}" x2="{cx1+8}" y2="{PB}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    out.append(f'<line x1="{cx0}" y1="{PB}" x2="{cx0}" y2="{PT-20}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    out.append(f'<path d="{path(curve)}" fill="none" stroke="{ACC}" stroke-width="3.2" stroke-linejoin="round"/>')
    for f in (8, 20, 50):
        out.append(f'<circle cx="{Xc(f):.1f}" cy="{Fy(steady(f)):.1f}" r="4.5" fill="{G}"/>')
    t = f'<g {FONT} font-size="13" fill="{G}">'
    for f in (0, 20, 40, 60, 80):
        t += f'<line x1="{Xc(f):.1f}" y1="{PB}" x2="{Xc(f):.1f}" y2="{PB+5}" stroke="{G}" stroke-width="2"/><text x="{Xc(f):.1f}" y="{PB+21}" text-anchor="middle">{f}</text>'
    t += f'<text x="{(cx0+cx1)/2}" y="{PB+44}" text-anchor="middle">Firing rate (Hz)</text>'
    t += f'<text x="{(cx0+cx1)/2}" y="{PT-30}" text-anchor="middle" font-size="14" font-weight="600">Force–frequency relationship</text>'
    t += f'<text x="{cx0-10}" y="{(PB+PT)/2}" text-anchor="middle" font-size="14" transform="rotate(-90 {cx0-10} {(PB+PT)/2})">Mean force</text>'
    t += '</g>'
    write('fig-3.svg', W, H, '\n'.join(out) + '\n' + t + '\n')


fig1()
fig2()
fig3()
