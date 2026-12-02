"""Figures for 'Proprioception, touch and reflexes'.
Run from the repo root: python3 tools/fig_prop.py
  -> posts/proprioception-touch-and-reflexes/fig-1.svg  (muscle spindle and Golgi tendon organ)
  -> posts/proprioception-touch-and-reflexes/fig-2.svg  (stretch reflex arc, knee jerk)
  -> posts/proprioception-touch-and-reflexes/fig-3.svg  (H-reflex and M-wave: EMG traces and recruitment curves)
  -> posts/proprioception-touch-and-reflexes/fig-4.svg  (standing balance: sources of information, ankle and hip strategies)
Fig 3 is schematic: biphasic waveforms (M at 7 ms, H at 32 ms), sigmoid recruitment,
H reduced by collision in proportion to M."""
import math

DIR = 'posts/proprioception-touch-and-reflexes/'
ACC = '#8a73b8'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


def path(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def txt(x, y, s, size=13, col=G, anchor='start', weight=None):
    w = f' font-weight="{weight}"' if weight else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}>{s}</text>'


def write(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def cord(cx, cy, sc=1.0):
    """Spinal cord cross-section, dorsal side up."""
    p = lambda dx, dy: f'{cx + dx * sc:.1f},{cy + dy * sc:.1f}'
    grey = (f'M{p(0,-14)} C{p(-10,-40)} {p(-30,-58)} {p(-42,-50)} C{p(-50,-42)} {p(-30,-22)} {p(-28,-6)} '
            f'C{p(-40,10)} {p(-62,26)} {p(-56,44)} C{p(-48,58)} {p(-22,40)} {p(0,16)} '
            f'C{p(22,40)} {p(48,58)} {p(56,44)} C{p(62,26)} {p(40,10)} {p(28,-6)} '
            f'C{p(30,-22)} {p(50,-42)} {p(42,-50)} C{p(30,-58)} {p(10,-40)} {p(0,-14)} z')
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{85*sc:.1f}" ry="{68*sc:.1f}" fill="#fff" stroke="{G}" stroke-width="2.5"/>'
            f'<path d="{grey}" fill="#eee" stroke="#999" stroke-width="1.5"/>')


# ---------------- Figure 1: spindle and tendon organ ----------------
def fig1():
    W, H = 780, 360
    o = []
    XL, XR = 50, 600            # muscle fibres
    ys = [130 + 22 * i for i in range(8)]   # 130..284
    SY = 207                    # spindle axis
    # tendon
    o.append(f'<path d="M{XR},{ys[0]-14} C{XR+60},{ys[0]-6} {XR+110},{SY-16} 760,{SY-12} L760,{SY+12} '
             f'C{XR+110},{SY+16} {XR+60},{ys[-1]+6} {XR},{ys[-1]+14} z" fill="#eee" stroke="#999" stroke-width="1.5"/>')
    for y in ys:
        if abs(y - SY) < 30:
            continue
        o.append(f'<line x1="{XL}" y1="{y}" x2="{XR}" y2="{y}" stroke="{G}" stroke-width="7" stroke-linecap="round" stroke-opacity="0.85"/>')
    # fibres beside the spindle (left and right of the capsule)
    for y in (SY - 11, SY + 11):
        o.append(f'<line x1="{XL}" y1="{y}" x2="185" y2="{y}" stroke="{G}" stroke-width="7" stroke-linecap="round" stroke-opacity="0.85"/>')
        o.append(f'<line x1="455" y1="{y}" x2="{XR}" y2="{y}" stroke="{G}" stroke-width="7" stroke-linecap="round" stroke-opacity="0.85"/>')
    # spindle capsule and intrafusal fibres
    o.append(f'<path d="M200,{SY} C250,{SY-30} 390,{SY-30} 440,{SY} C390,{SY+30} 250,{SY+30} 200,{SY} z" fill="#fff" stroke="{G}" stroke-width="2"/>')
    for dy in (-6, 0, 6):
        o.append(f'<line x1="196" y1="{SY+dy}" x2="444" y2="{SY+dy}" stroke="#999" stroke-width="2.2"/>')
        o.append(f'<line x1="214" y1="{SY+dy}" x2="270" y2="{SY+dy}" stroke="{G}" stroke-width="2.6"/>')
        o.append(f'<line x1="370" y1="{SY+dy}" x2="426" y2="{SY+dy}" stroke="{G}" stroke-width="2.6"/>')
    # Ia annulospiral ending
    coil = [(300 + i * 0.5, SY + 10 * math.sin(i * 0.5)) for i in range(0, 81)]
    o.append(f'<path d="{path(coil)}" fill="none" stroke="{ACC}" stroke-width="2.6"/>')
    o.append(f'<path d="M320,{SY-10} C320,{SY-60} 300,{SY-110} 300,60" fill="none" stroke="{ACC}" stroke-width="3"/>')
    # II ending
    for dx in (0, 8, 16):
        o.append(f'<line x1="{352+dx}" y1="{SY-8}" x2="{352+dx}" y2="{SY+8}" stroke="{ACC}" stroke-width="1.8"/>')
    o.append(f'<path d="M360,{SY-10} C362,{SY-60} 390,{SY-110} 400,60" fill="none" stroke="{ACC}" stroke-width="2"/>')
    # gamma motor neuron to both poles
    o.append(f'<path d="M150,60 C150,120 200,150 232,{SY-8}" fill="none" stroke="{G}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    o.append(f'<path d="M150,60 C170,110 330,140 400,{SY-8}" fill="none" stroke="{G}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    for x in (232, 400):
        o.append(f'<circle cx="{x}" cy="{SY-8}" r="3" fill="{G}"/>')
    # Golgi tendon organ
    gx, gy = 618, 150
    o.append(f'<ellipse cx="{gx}" cy="{gy}" rx="26" ry="11" fill="#fff" stroke="{G}" stroke-width="2"/>')
    for dy in (-5, 0, 5):
        o.append(f'<line x1="{gx-26}" y1="{gy+dy}" x2="{gx+26}" y2="{gy+dy}" stroke="#bbb" stroke-width="1.5"/>')
    o.append(f'<path d="M{gx-14},{gy-4} L{gx-6},{gy+4} L{gx+2},{gy-4} L{gx+10},{gy+4} L{gx+16},{gy-2}" fill="none" stroke="{ACC}" stroke-width="2"/>')
    o.append(f'<path d="M{gx},{gy-11} C{gx},{gy-50} {gx+20},{gy-70} {gx+30},60" fill="none" stroke="{ACC}" stroke-width="2.6"/>')
    t = ''
    t += txt(300, 50, 'Ia afferent', 13, ACC, 'end', 600)
    t += txt(300, 34, 'length and velocity', 12, ACC, 'end')
    t += txt(400, 50, 'II afferent', 13, ACC, 'start', 600)
    t += txt(400, 34, 'length', 12, ACC, 'start')
    t += txt(150, 50, 'γ motor neuron', 13, G, 'middle', 600)
    t += txt(gx + 30, 50, 'Ib afferent', 13, ACC, 'middle', 600)
    t += txt(gx + 30, 34, 'force', 12, ACC, 'middle')
    t += f'<line x1="320" y1="{SY+20}" x2="320" y2="{ys[-1]+22}" stroke="#bbb" stroke-width="1.2"/>'
    t += txt(320, ys[-1] + 40, 'muscle spindle (in parallel)', 13, G, 'middle', 600)
    t += txt(320, ys[-1] + 56, 'with intrafusal fibres inside', 12, '#888', 'middle')
    t += txt(775, gy - 58, 'Golgi tendon organ', 13, G, 'end', 600)
    t += txt(775, gy - 42, '(in series)', 12, '#888', 'end')
    t += txt(XL, ys[-1] + 40, 'extrafusal muscle fibres', 13, '#888')
    t += txt(688, SY + 5, 'tendon', 13, '#888', 'middle')
    write('fig-1.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


# ---------------- Figure 2: stretch reflex arc ----------------
def fig2():
    W, H = 780, 470
    o = []
    cx, cy = 150, 140
    o.append(cord(cx, cy))
    # leg (seated, side view): hip left, knee right, shank down
    hip, knee, ankle = (300, 330), (590, 330), (620, 455)
    o.append(f'<line x1="{hip[0]}" y1="{hip[1]}" x2="{knee[0]}" y2="{knee[1]}" stroke="#bbb" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<line x1="{knee[0]}" y1="{knee[1]}" x2="{ankle[0]}" y2="{ankle[1]}" stroke="#bbb" stroke-width="11" stroke-linecap="round"/>')
    # quadriceps above, hamstrings below
    o.append(f'<path d="M320,314 C380,262 500,262 565,306 C500,318 380,320 320,314 z" fill="#fff" stroke="{G}" stroke-width="2.5"/>')
    o.append(f'<path d="M320,348 C390,392 500,392 570,352 C500,342 390,340 320,348 z" fill="#fff" stroke="{G}" stroke-width="2.5"/>')
    # patellar tendon and patella
    o.append(f'<path d="M565,306 C585,310 600,318 604,330 C606,342 606,352 604,362" fill="none" stroke="#999" stroke-width="4"/>')
    o.append(f'<ellipse cx="604" cy="330" rx="7" ry="11" fill="#ddd" stroke="#999" stroke-width="1.5"/>')
    # hammer
    o.append(f'<line x1="618" y1="350" x2="700" y2="300" stroke="{G}" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<rect x="606" y="338" width="22" height="16" rx="4" transform="rotate(-31 617 346)" fill="{G}"/>')
    # spindle in quadriceps
    sp = (440, 288)
    o.append(f'<ellipse cx="{sp[0]}" cy="{sp[1]}" rx="18" ry="5" fill="#fff" stroke="{ACC}" stroke-width="2"/>')
    # Ia afferent to dorsal horn
    dh = (cx + 30, cy - 34)
    o.append(f'<path d="M{sp[0]},{sp[1]-5} C{sp[0]},180 {cx+130},40 {cx+70},{cy-70} C{cx+50},{cy-62} {dh[0]+8},{dh[1]-6} {cx+30},{cy+18}" '
             f'fill="none" stroke="{ACC}" stroke-width="3" marker-end="url(#aa)"/>')
    # alpha motor neurons in ventral horn
    aq = (cx + 36, cy + 30)
    ah = (cx + 14, cy + 44)
    inter = (cx + 6, cy + 14)
    o.append(f'<line x1="{cx+30}" y1="{cy+18}" x2="{inter[0]+5}" y2="{inter[1]}" stroke="{ACC}" stroke-width="2"/>')
    # quad motor axon
    o.append(f'<path d="M{aq[0]},{aq[1]} C{cx+110},{cy+60} 380,220 400,282" fill="none" stroke="{G}" stroke-width="3" marker-end="url(#ag)"/>')
    # interneuron -> hamstring MN (inhibitory), hamstring axon
    o.append(f'<line x1="{inter[0]}" y1="{inter[1]}" x2="{ah[0]}" y2="{ah[1]-6}" stroke="{G}" stroke-width="2"/>')
    o.append(f'<line x1="{ah[0]-6}" y1="{ah[1]-8}" x2="{ah[0]+6}" y2="{ah[1]-4}" stroke="{G}" stroke-width="2.5"/>')
    o.append(f'<path d="M{ah[0]},{ah[1]} C{cx},{cy+150} 330,390 420,378" fill="none" stroke="#999" stroke-width="2.5" stroke-dasharray="6 5"/>')
    o.append(f'<circle cx="{inter[0]}" cy="{inter[1]}" r="5" fill="#fff" stroke="{G}" stroke-width="2"/>')
    o.append(f'<circle cx="{aq[0]}" cy="{aq[1]}" r="7" fill="{G}"/>')
    o.append(f'<circle cx="{ah[0]}" cy="{ah[1]}" r="6" fill="#999"/>')
    # knee extension arrow
    o.append(f'<path d="M640,450 C680,430 700,400 708,370" fill="none" stroke="{G}" stroke-width="2.2" marker-end="url(#ag)"/>')
    t = ''
    t += txt(cx, cy - 82, 'Spinal cord', 14, G, 'middle', 600)
    t += txt(cx + 140, 70, 'Ia afferent', 13, ACC, 'start', 600)
    t += txt(cx + 140, 86, 'from spindle', 12, ACC)
    t += txt(20, cy + 92, '● α motor neurons', 12, G)
    t += txt(20, cy + 108, '○ inhibitory interneuron', 12, G)
    t += txt(300, 185, 'α motor axon', 12, G)
    t += txt(416, 293, 'spindle', 12, ACC, 'end')
    t += txt(470, 254, 'Quadriceps contracts', 13, G, 'middle', 600)
    t += txt(450, 412, 'Hamstrings', 13, G, 'middle', 600)
    t += txt(450, 428, 'inhibited (reciprocal inhibition)', 12, '#888', 'middle')
    t += txt(704, 296, 'tap', 13, G)
    t += txt(775, 352, 'knee extends', 13, G, 'end')
    write('fig-2.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


# ---------------- Figure 3: H-reflex and M-wave ----------------
def wave(t, t0, tau):
    u = (t - t0) / tau
    return -u * math.exp(0.5 - u * u / 2)


def sig(x, c, k):
    return 1 / (1 + math.exp(-(x - c) / k))


def Mrec(x):
    return sig(x, 0.55, 0.07)


def Hrec(x):
    return 0.62 * sig(x, 0.3, 0.05) / sig(1, 0.3, 0.05) * (1 - Mrec(x)) / (1 - Mrec(0.38)) * 0.9


def fig3():
    W, H = 800, 380
    o = []
    # left: traces at three intensities
    X0, X1 = 140, 430
    T = 50.0
    X = lambda t: X0 + (X1 - X0) * t / T
    levels = [('low', 0.3), ('medium', 0.45), ('high', 1.0)]
    hm = max(Hrec(i / 200) for i in range(201))
    for k, (name, x) in enumerate(levels):
        y0 = 90 + 100 * k
        m, h = Mrec(x), Hrec(x)
        ts = [i * 0.05 for i in range(int(T / 0.05) + 1)]
        v = [m * wave(t, 7, 1.6) + h * wave(t, 32, 2.2) for t in ts]
        o.append(f'<line x1="{X0}" y1="{y0}" x2="{X1}" y2="{y0}" stroke="#e4e4e4" stroke-width="1"/>')
        o.append(f'<line x1="{X(0):.1f}" y1="{y0-10}" x2="{X(0):.1f}" y2="{y0+10}" stroke="{G}" stroke-width="2"/>')
        o.append(f'<path d="{path([(X(t), y0 - 34 * a) for t, a in zip(ts, v)])}" fill="none" stroke="{G}" stroke-width="2.2"/>')
        o.append(txt(X0 - 16, y0 - 2, name, 13, G, 'end', 600))
        o.append(txt(X0 - 16, y0 + 14, 'intensity', 12, '#888', 'end'))
        if m > 0.05:
            o.append(txt(X(7) + 14, y0 - 22, 'M', 13, G, 'start', 600))
        if h > 0.05:
            o.append(txt(X(32) + 16, y0 - 22, 'H', 13, ACC, 'start', 600))
    o.append(f'<line x1="{X0}" y1="345" x2="{X1+8}" y2="345" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    for t in (0, 10, 20, 30, 40, 50):
        o.append(f'<line x1="{X(t):.1f}" y1="345" x2="{X(t):.1f}" y2="350" stroke="{G}" stroke-width="2"/>' + txt(X(t), 366, t, 12, G, 'middle'))
    o.append(txt(X1 + 8, 330, 'ms', 12, G, 'end'))
    o.append(txt(X(0), 44, 'stimulus', 12, '#888', 'middle'))
    o.append(txt((X0 + X1) / 2, 24, 'Soleus EMG after tibial nerve stimulation', 14, G, 'middle', 600))
    # right: recruitment curves
    C0, C1, CB, CT = 520, 770, 300, 70
    Xc = lambda x: C0 + (C1 - C0) * x
    Yc = lambda a: CB - (CB - CT) * a
    xs = [i / 200 for i in range(201)]
    o.append(f'<line x1="{C0}" y1="{CB}" x2="{C1+8}" y2="{CB}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    o.append(f'<line x1="{C0}" y1="{CB}" x2="{C0}" y2="{CT-20}" stroke="{G}" stroke-width="2" marker-end="url(#ag)"/>')
    for name, x in levels:
        o.append(f'<line x1="{Xc(x):.1f}" y1="{CB}" x2="{Xc(x):.1f}" y2="{CT}" stroke="#ccc" stroke-width="1.2" stroke-dasharray="3 4"/>')
    o.append(f'<path d="{path([(Xc(x), Yc(Mrec(x))) for x in xs])}" fill="none" stroke="{G}" stroke-width="3"/>')
    o.append(f'<path d="{path([(Xc(x), Yc(Hrec(x))) for x in xs])}" fill="none" stroke="{ACC}" stroke-width="3"/>')
    xh = max(xs, key=Hrec)
    o.append(f'<line x1="{C0}" y1="{Yc(1):.1f}" x2="{C1}" y2="{Yc(1):.1f}" stroke="{G}" stroke-width="1" stroke-dasharray="6 5"/>')
    o.append(txt(Xc(xh), Yc(Hrec(xh)) - 10, 'H<tspan baseline-shift="sub" font-size="9">max</tspan>', 13, ACC, 'middle', 600))
    o.append(txt(C1, Yc(1) - 8, 'M<tspan baseline-shift="sub" font-size="9">max</tspan>', 13, G, 'end', 600))
    o.append(txt(Xc(0.9), Yc(0.82), 'M-wave', 13, G, 'end'))
    o.append(txt(Xc(0.68), Yc(0.16), 'H-reflex', 13, ACC, 'start'))
    o.append(txt((C0 + C1) / 2, CB + 24, 'Stimulus intensity', 13, G, 'middle'))
    o.append(f'<text x="{C0-14}" y="{(CB+CT)/2}" text-anchor="middle" {FONT} font-size="13" fill="{G}" transform="rotate(-90 {C0-14} {(CB+CT)/2})">Response amplitude</text>')
    o.append(txt((C0 + C1) / 2, 24, 'Recruitment curves', 14, G, 'middle', 600))
    write('fig-3.svg', W, H, '\n'.join(o) + '\n')


# ---------------- Figure 4: balance ----------------
def figure(ax, ay, lean=0.0, hip=0.0, col=G):
    """Side-view stick figure facing right. lean: whole body about ankle (deg, + forward);
    hip: trunk flexion (deg) with hips shifted back."""
    def rot(px, py, cx, cy, a):
        a = math.radians(a)
        dx, dy = px - cx, py - cy
        return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
    leg = 150
    hx, hy = ax - hip * 0.9, ay - leg
    kx, ky = (ax + hx) / 2 + 4, (ay + hy) / 2
    trunk = 110
    sx, sy = hx, hy - trunk
    sx, sy = rot(sx, sy, hx, hy, hip)
    head = rot(hx, hy - trunk - 22, hx, hy, hip)
    pts = [(ax, ay), (kx, ky), (hx, hy), (sx, sy), head]
    pts = [rot(px, py, ax, ay, lean) for px, py in pts]
    (A, K, Hp, S, Hd) = pts
    s = (f'<polyline points="{A[0]:.1f},{A[1]:.1f} {K[0]:.1f},{K[1]:.1f} {Hp[0]:.1f},{Hp[1]:.1f} {S[0]:.1f},{S[1]:.1f}" '
         f'fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    s += f'<circle cx="{Hd[0]:.1f}" cy="{Hd[1]:.1f}" r="16" fill="#fff" stroke="{col}" stroke-width="3.5"/>'
    s += f'<line x1="{ax-14}" y1="{ay}" x2="{ax+36}" y2="{ay}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
    com = ((Hp[0] * 2 + S[0]) / 3, (Hp[1] * 2 + S[1]) / 3 + 6)
    return s, Hd, com


def fig4():
    W, H = 800, 420
    GY = 360
    o = []
    o.append(f'<line x1="20" y1="{GY+3}" x2="780" y2="{GY+3}" stroke="#bbb" stroke-width="2"/>')
    # panel 1: quiet standing with sources
    ax = 150
    s, hd, com = figure(ax, GY)
    o.append(s)
    o.append(f'<line x1="{com[0]:.1f}" y1="{com[1]:.1f}" x2="{com[0]:.1f}" y2="{GY+18}" stroke="{ACC}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    o.append(f'<circle cx="{com[0]:.1f}" cy="{com[1]:.1f}" r="7" fill="{ACC}"/>')
    o.append(f'<line x1="{ax-14}" y1="{GY+20}" x2="{ax+36}" y2="{GY+20}" stroke="{G}" stroke-width="1.5"/>'
             f'<line x1="{ax-14}" y1="{GY+14}" x2="{ax-14}" y2="{GY+26}" stroke="{G}" stroke-width="1.5"/>'
             f'<line x1="{ax+36}" y1="{GY+14}" x2="{ax+36}" y2="{GY+26}" stroke="{G}" stroke-width="1.5"/>')
    # sources
    eye = (hd[0] + 8, hd[1] - 3)
    ear = (hd[0] - 3, hd[1] + 1)
    o.append(f'<circle cx="{eye[0]:.1f}" cy="{eye[1]:.1f}" r="3" fill="{G}"/>')
    o.append(f'<circle cx="{ear[0]:.1f}" cy="{ear[1]:.1f}" r="4" fill="none" stroke="{ACC}" stroke-width="2"/>')
    t = ''
    t += f'<line x1="{eye[0]+6:.1f}" y1="{eye[1]:.1f}" x2="{eye[0]+56:.1f}" y2="{eye[1]-14:.1f}" stroke="#bbb" stroke-width="1.2"/>' + txt(eye[0] + 60, eye[1] - 12, 'vision', 13, G)
    t += f'<line x1="{ear[0]-6:.1f}" y1="{ear[1]:.1f}" x2="{ear[0]-46:.1f}" y2="{ear[1]-14:.1f}" stroke="#bbb" stroke-width="1.2"/>' + txt(ear[0] - 50, ear[1] - 26, 'vestibular', 13, ACC, 'end') + txt(ear[0] - 50, ear[1] - 10, 'system', 13, ACC, 'end')
    t += f'<line x1="{ax+40}" y1="{GY-6}" x2="{ax+70}" y2="{GY-40}" stroke="#bbb" stroke-width="1.2"/>' + txt(ax + 74, GY - 56, 'muscles, joints', 13, G) + txt(ax + 74, GY - 40, 'and sole of foot', 13, G)
    t += txt(com[0] - 14, com[1] + 4, 'centre of mass', 12, ACC, 'end')
    t += txt(ax + 11, GY + 42, 'base of support', 12, '#888', 'middle')
    t += txt(ax + 11, 30, 'Sources of information', 14, G, 'middle', 600)
    # panel 2: ankle strategy
    ax2 = 450
    s, hd, com = figure(ax2, GY, col='#ccc')
    o.append(s)
    s, hd, com = figure(ax2, GY, lean=8)
    o.append(s)
    o.append(f'<circle cx="{com[0]:.1f}" cy="{com[1]:.1f}" r="7" fill="{ACC}"/>')
    r = 230
    p0 = (ax2 + r * math.sin(math.radians(12)), GY - r * math.cos(math.radians(12)))
    p1 = (ax2 + r * math.sin(math.radians(22)), GY - r * math.cos(math.radians(22)))
    o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0,0 {p0[0]:.1f},{p0[1]:.1f}" fill="none" stroke="{ACC}" stroke-width="2.5" marker-start="url(#aa)" marker-end="url(#aa)"/>')
    t += txt(ax2 + 11, 30, 'Ankle strategy', 14, G, 'middle', 600)
    t += txt(ax2 + 11, 48, 'small, slow sway', 12, '#888', 'middle')
    t += txt(ax2 + 11, GY + 42, 'body sways as one piece about the ankle', 12, '#888', 'middle')
    # panel 3: hip strategy
    ax3 = 680
    s, hd, com = figure(ax3, GY, col='#ccc')
    o.append(s)
    s, hd, com = figure(ax3, GY, hip=35)
    o.append(s)
    o.append(f'<circle cx="{com[0]:.1f}" cy="{com[1]:.1f}" r="7" fill="{ACC}"/>')
    hx, hy = ax3 - 35 * 0.9, GY - 150
    o.append(f'<line x1="{ax3-6}" y1="{hy+16}" x2="{hx-4:.1f}" y2="{hy+16}" stroke="{ACC}" stroke-width="2.5" marker-end="url(#aa)"/>')
    t += txt(ax3, 30, 'Hip strategy', 14, G, 'middle', 600)
    t += txt(ax3, 48, 'larger, faster disturbances', 12, '#888', 'middle')
    t += txt(ax3, GY + 42, 'trunk and hips move', 12, '#888', 'middle')
    write('fig-4.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


fig1()
fig2()
fig3()
fig4()
