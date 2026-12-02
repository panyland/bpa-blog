"""Figures for 'How the brain controls movement'.
Run from the repo root: python3 tools/fig_brain.py
  -> posts/how-the-brain-controls-movement/fig-1.svg  (lateral view of the left hemisphere: motor areas,
     deep basal ganglia and thalamus projected as dashed outlines, cerebellum, brainstem, corticospinal tract)
  -> posts/how-the-brain-controls-movement/fig-2.svg  (circuit: cortex, basal ganglia and cerebellar loops
     through the thalamus, corticospinal tract, sensory feedback)
Anatomy is schematic but placed as in a lateral view: front of the head to the left."""
import math

DIR = 'posts/how-the-brain-controls-movement/'
ACC = '#8a73b8'
ACCL = '#cfc4e6'
G = '#444'
FONT = 'font-family="Open Sans, sans-serif"'
MARK = (f'<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{G}"/></marker>'
        f'<marker id="agr" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.5" markerHeight="3.5" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>')


def txt(x, y, s, size=13, col=G, anchor='start', weight=None):
    w = f' font-weight="{weight}"' if weight else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{col}"{w}>{s}</text>'


def write(name, w, h, body, defs=''):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
           f'<defs>{MARK}{defs}</defs>\n<rect width="{w}" height="{h}" fill="#fff"/>\n{body}</svg>\n')
    open(DIR + name, 'w').write(svg)
    print(DIR + name)


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def poly(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


# ---------------- Figure 1: lateral view ----------------
BRAIN = ('M118,262 C92,205 104,118 190,78 C262,44 400,34 492,62 '
         'C578,90 628,170 606,246 C600,268 584,282 556,286 '
         'C520,290 492,296 470,312 C440,338 382,352 300,346 '
         'C250,342 216,330 204,312 C194,296 200,282 214,274 '
         'C190,272 150,276 118,262 z')


def fig1():
    W, H = 800, 560
    o = []
    # spinal cord and brainstem (drawn first, cerebrum covers the top)
    o.append('<path d="M392,292 C386,320 372,340 380,362 C388,384 400,404 404,430 L408,540 '
             'L428,540 L428,430 C430,404 438,380 440,350 C442,330 444,312 446,296 z" '
             'fill="#f2f2f2" stroke="#999" stroke-width="2"/>')
    # cerebellum with folia
    cb = 'M446,318 C458,288 540,276 590,290 C622,302 626,350 598,372 C566,396 496,396 466,378 C446,366 438,342 446,318 z'
    o.append(f'<clipPath id="cbc"><path d="{cb}"/></clipPath>')
    o.append(f'<path d="{cb}" fill="#f2f2f2" stroke="{G}" stroke-width="2.2"/>')
    fol = ''.join(f'<path d="M430,{y} C480,{y-14} 560,{y-14} 640,{y+2}" fill="none" stroke="#bbb" stroke-width="1.2"/>' for y in range(300, 400, 11))
    o.append(f'<g clip-path="url(#cbc)">{fol}</g>')
    # cerebrum
    o.append(f'<clipPath id="brc"><path d="{BRAIN}"/></clipPath>')
    o.append(f'<path d="{BRAIN}" fill="#fff" stroke="none"/>')
    # central sulcus (sampled), motor strip, somatosensory strip, premotor area
    cs = bez((372, 40), (352, 110), (338, 160), (334, 196)) + bez((334, 196), (330, 220), (318, 238), (306, 252))[1:]
    shift = lambda pts, dx, dy=0: [(x + dx, y + dy) for x, y in pts]
    m1 = cs + shift(cs, -40, 0)[::-1]
    s1 = cs + shift(cs, 36, 0)[::-1]
    pm = shift(cs, -40)[:55] + shift(cs, -96)[:55][::-1]
    clip = 'clip-path="url(#brc)"'
    o.append(f'<g {clip}>')
    o.append(f'<path d="{poly(pm)} z" fill="{ACCL}" fill-opacity="0.55"/>')
    o.append(f'<path d="{poly(s1)} z" fill="#e6e6e6"/>')
    o.append(f'<path d="{poly(m1)} z" fill="{ACC}" fill-opacity="0.75"/>')
    # faint sulci for orientation
    for d in ('M150,150 C200,140 240,138 290,132', 'M140,205 C190,196 240,192 288,186',
              'M250,292 C320,282 390,268 450,250', 'M410,140 C450,150 490,170 520,200',
              'M520,110 C540,150 560,190 575,240'):
        o.append(f'<path d="{d}" fill="none" stroke="#ddd" stroke-width="1.6"/>')
    o.append(f'<path d="{poly(cs)}" fill="none" stroke="{G}" stroke-width="2.2"/>')
    # lateral fissure
    o.append('<path d="M214,274 C262,262 330,248 400,232 C430,224 452,214 466,200" fill="none" stroke="#666" stroke-width="2.2"/>')
    o.append('</g>')
    o.append(f'<path d="{BRAIN}" fill="none" stroke="{G}" stroke-width="2.6"/>')
    # deep structures, projected (dashed)
    # caudate: large head in front, body arching back, thin tail curving down and forward into the temporal lobe
    caud = ('M292,214 C268,196 266,150 304,132 C346,114 414,120 446,148 '
            'C470,170 474,206 462,236 C452,262 430,282 404,290 C392,294 380,292 372,288 '
            'C386,286 402,280 418,270 C440,256 452,234 454,210 C456,184 440,160 408,150 '
            'C374,140 336,146 322,164 C316,174 318,190 324,198 C316,210 304,216 292,214 z')
    o.append(f'<path d="{caud}" fill="{ACC}" fill-opacity="0.18" stroke="{ACC}" stroke-width="1.6" stroke-dasharray="5 3"/>')
    o.append(f'<ellipse cx="350" cy="206" rx="40" ry="26" fill="{ACC}" fill-opacity="0.18" stroke="{ACC}" stroke-width="1.6" stroke-dasharray="5 3"/>')
    o.append(f'<ellipse cx="400" cy="214" rx="22" ry="15" fill="#888" fill-opacity="0.12" stroke="#888" stroke-width="1.6" stroke-dasharray="5 3"/>')
    # corticospinal tract: from the arm/hand part of M1 through the internal capsule, brainstem, decussation
    tract = bez((346, 92), (360, 140), (372, 180), (378, 216)) + bez((378, 216), (386, 260), (408, 300), (410, 350))[1:] + \
        bez((410, 350), (412, 390), (414, 420), (416, 448))[1:] + [(418, 528)]
    o.append(f'<path d="{poly(tract)}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="{poly(tract)}" fill="none" stroke="{ACC}" stroke-width="3.5" stroke-linecap="round" marker-end="url(#aa)"/>')
    # decussation mark
    o.append(f'<path d="M404,442 L428,458 M428,442 L404,458" stroke="{G}" stroke-width="1.6"/>')
    # body map labels on the motor strip
    for (x, y, s) in ((334, 74, 'leg'), (318, 150, 'hand'), (298, 222, 'face')):
        o.append(txt(x, y, s, 11, '#fff', 'middle', 600))
    t = ''
    lead = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#aaa" stroke-width="1.2"/>'
    # top labels
    t += lead(352, 54, 352, 26) + txt(352, 20, 'primary motor cortex', 13, ACC, 'middle', 600)
    t += lead(392, 58, 470, 26) + txt(470, 20, 'somatosensory cortex', 13, '#777', 'start')
    t += lead(286, 70, 210, 36) + txt(210, 30, 'premotor and', 13, G, 'end') + txt(210, 46, 'supplementary motor areas', 13, G, 'end')
    # deep structures (right side)
    t += lead(452, 170, 640, 150) + txt(646, 146, 'basal ganglia', 13, ACC, 'start', 600) + txt(646, 162, '(deep inside, dashed)', 12, '#888')
    t += lead(420, 216, 640, 210) + txt(646, 214, 'thalamus (deep)', 13, '#777')
    t += lead(612, 330, 640, 300) + txt(646, 300, 'cerebellum', 13, G, 'start', 600)
    t += lead(436, 400, 640, 400) + txt(646, 404, 'brainstem', 13, G, 'start', 600)
    t += lead(430, 450, 640, 452) + txt(646, 448, 'most fibres cross', 12, G) + txt(646, 464, 'to the other side', 12, G)
    t += lead(430, 510, 640, 510) + txt(646, 514, 'spinal cord', 13, G, 'start', 600)
    # tract label (left)
    t += lead(404, 330, 280, 410) + txt(276, 414, 'corticospinal tract', 13, ACC, 'end', 600)
    # lobes
    t += txt(190, 176, 'frontal lobe', 12, '#aaa', 'middle')
    t += txt(470, 110, 'parietal lobe', 12, '#aaa', 'middle')
    t += txt(570, 250, 'occipital', 12, '#aaa', 'middle')
    t += txt(330, 318, 'temporal lobe', 12, '#aaa', 'middle')
    t += txt(60, 540, '← front', 12, '#888')
    write('fig-1.svg', W, H, '\n'.join(o) + '\n' + t + '\n')


# ---------------- Figure 2: circuit ----------------
def box(x0, y0, x1, y1, title, sub=None, col=G, fill='#fff'):
    s = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="{fill}" stroke="{col}" stroke-width="2.2"/>'
    cy = (y0 + y1) / 2 + (5 if sub is None else -3)
    s += txt((x0 + x1) / 2, cy, title, 14, col, 'middle', 600)
    if sub:
        s += txt((x0 + x1) / 2, cy + 17, sub, 12, '#888', 'middle')
    return s


def arrow(pts, col=G, w=2.2, mk='ag', dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" marker-end="url(#{mk})"{d}/>'


def fig2():
    W, H = 780, 480
    o = []
    # cerebral cortex
    o.append(f'<rect x="40" y="30" width="660" height="64" rx="12" fill="#fff" stroke="{G}" stroke-width="2.2"/>')
    o.append(txt(52, 22, 'Cerebral cortex', 13, G, 'start', 600))
    o.append(f'<rect x="56" y="44" width="200" height="36" rx="8" fill="{ACC}" fill-opacity="0.75"/>' + txt(156, 67, 'primary motor cortex', 13, '#fff', 'middle', 600))
    o.append(arrow([(294, 62), (262, 62)]))
    o.append(f'<rect x="296" y="44" width="200" height="36" rx="8" fill="{ACCL}" fill-opacity="0.55"/>' + txt(396, 67, 'premotor areas: plan', 13, G, 'middle'))
    o.append(f'<rect x="512" y="44" width="172" height="36" rx="8" fill="#e6e6e6"/>' + txt(598, 67, 'somatosensory cortex', 13, G, 'middle'))
    # second row
    o.append(box(130, 160, 290, 206, 'Basal ganglia', None, ACC))
    o.append(box(330, 160, 450, 206, 'Thalamus', None, '#777'))
    o.append(box(490, 160, 650, 206, 'Cerebellum', None, G))
    o.append(txt(210, 226, 'selects and gates', 12, '#888', 'middle') + txt(210, 241, 'movements', 12, '#888', 'middle'))
    o.append(txt(570, 226, 'compares intended and', 12, '#888', 'middle') + txt(570, 241, 'actual movement', 12, '#888', 'middle'))
    # basal ganglia loop
    o.append(arrow([(180, 94), (180, 156)], ACC))
    o.append(arrow([(290, 176), (326, 176)], ACC))
    o.append(arrow([(372, 160), (372, 98)], '#777'))
    # cerebellar loop
    o.append(arrow([(560, 94), (560, 156)]))
    o.append(txt(566, 128, 'copy of the command', 12, '#888') + txt(566, 143, '(via the pons)', 12, '#888'))
    o.append(arrow([(490, 190), (454, 190)]))
    o.append(arrow([(410, 160), (410, 98)], '#777'))
    # corticospinal tract
    o.append(arrow([(92, 94), (92, 316)], ACC, 4, 'aa'))
    o.append(f'<text x="80" y="210" text-anchor="middle" {FONT} font-size="13" font-weight="600" fill="{ACC}" transform="rotate(-90 80 210)">corticospinal tract</text>')
    # spinal cord and muscle
    o.append(box(40, 320, 300, 370, 'Spinal cord', 'motor neurons, interneurons, reflexes'))
    o.append(box(40, 420, 300, 466, 'Muscle'))
    o.append(arrow([(150, 370), (150, 416)]))
    o.append(arrow([(220, 420), (220, 374)], '#888', 2, 'agr'))
    o.append(txt(142, 398, 'α motor neurons', 12, G, 'end') + txt(228, 398, 'reflex input', 12, '#888'))
    # sensory feedback
    o.append(f'<polyline points="300,443 720,443 720,120" fill="none" stroke="#888" stroke-width="2.2"/>')
    o.append(arrow([(720, 120), (720, 100), (690, 100), (690, 98)], '#888', 2.2, 'agr'))
    o.append(arrow([(720, 183), (654, 183)], '#888', 2.2, 'agr'))
    o.append(f'<text x="738" y="300" text-anchor="middle" {FONT} font-size="13" fill="#888" transform="rotate(-90 738 300)">sensory feedback</text>')
    o.append(txt(510, 436, 'from muscle spindles, tendon organs, joints and skin', 12, '#888', 'middle'))
    write('fig-2.svg', W, H, '\n'.join(o) + '\n')


fig1()
fig2()
