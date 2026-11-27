"""Generate line-art thumbnails: posts/<slug>/thumb.svg, and wire them into index.html.
Run from the repo root: python3 tools/thumbs.py. Edit an entry in THUMBS and rerun to change one image.
In bodies, ACC = part accent colour; markers: url(#ag) grey arrowhead, url(#aa) accent arrowhead."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topics import PARTS

COLORS = ["#9dbbdc", "#e0a3a3", "#bba8dd", "#e8c08f", "#e3a9c2",
          "#95cfc2", "#b1cf98", "#d8c98a", "#a9b3bf"]  # same as .part-N in style.css

TEMPLATE = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="400" height="300">
<defs>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
<marker id="aa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="ACC"/></marker>
</defs>
<rect width="400" height="300" fill="#fff"/>
<g fill="none" stroke="#444" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
BODY
</g>
</svg>
'''

def outline(shapes):
    """Outline of the union of shapes: thick grey copy underneath, white copy on top."""
    return (f'<g fill="#444" stroke="#444" stroke-width="8">{shapes}</g>'
            f'<g fill="#fff" stroke="#fff" stroke-width="1">{shapes}</g>')

HEART = 'M0,6 C0,-2 10,-2 10,6 C10,-2 20,-2 20,6 C20,13 10,18 10,22 C10,18 0,13 0,6 Z'

def fibres():
    out = []
    i = 0
    for row, y in enumerate(range(60, 250, 26)):
        off = 13 if row % 2 else 0
        for x in range(60 + off, 350, 26):
            if ((x - 200) / 148) ** 2 + ((y - 150) / 104) ** 2 <= 1:
                i += 1
                fill = "ACC" if (i * 7) % 5 < 2 else "none"
                out.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{fill}" stroke-width="2.5"/>')
    return '<ellipse cx="200" cy="150" rx="165" ry="120"/>' + "".join(out)

def osteons():
    out = []
    for k in range(6):
        a = math.radians(k * 60 + 30)
        out.append(f'<circle cx="{320 + 32*math.cos(a):.0f}" cy="{150 + 32*math.sin(a):.0f}" r="6" stroke="ACC" stroke-width="3"/>')
    return "".join(out)

THUMBS = {
 # Part 1
 "biology-of-sport-and-exercise-as-a-field-of-science": f'''
<line x1="70" y1="258" x2="330" y2="258"/>
<circle cx="205" cy="68" r="18"/>
<path d="M203 87 L192 170"/>
<path d="M200 108 L226 134 L248 112"/>
<path d="M200 108 L178 138 L158 152"/>
<path d="M192 170 L226 204 L216 250"/>
<path d="M192 170 L166 212 L128 222"/>
<path transform="translate(188 108)" d="{HEART}" fill="ACC" stroke="ACC" stroke-width="2"/>''',
 "newtons-laws-and-the-moving-body": '''
<line x1="40" y1="250" x2="360" y2="250"/>
<path d="M60 240 Q200 -10 340 240" stroke-dasharray="2 12" stroke-width="4"/>
<circle cx="200" cy="115" r="16" fill="ACC" stroke="ACC"/>
<path d="M200 140 L200 205" marker-end="url(#ag)"/>
<path d="M222 115 L292 115" stroke="ACC" marker-end="url(#aa)"/>''',
 "the-skeleton-as-a-system-of-levers": '''
<line x1="110" y1="70" x2="110" y2="170"/>
<line x1="110" y1="180" x2="330" y2="180" stroke-width="8"/>
<path d="M110 186 L92 222 L128 222 Z"/>
<line x1="70" y1="224" x2="150" y2="224"/>
<circle cx="330" cy="215" r="16"/>
<path d="M330 186 L330 196"/>
<path d="M160 260 L160 196" stroke="ACC" stroke-width="5" marker-end="url(#aa)"/>''',
 "bone-as-living-tissue": outline(
    '<rect x="70" y="138" width="160" height="24"/>'
    '<circle cx="66" cy="128" r="22"/><circle cx="66" cy="172" r="22"/>'
    '<circle cx="234" cy="128" r="22"/><circle cx="234" cy="172" r="22"/>') + '''
<line x1="100" y1="150" x2="200" y2="150" stroke-dasharray="6 10" stroke-width="3"/>
<circle cx="320" cy="150" r="48"/>
<circle cx="320" cy="150" r="16" stroke-dasharray="4 6" stroke-width="3"/>''' + osteons(),
 "tendons-ligaments-and-cartilage": '''
<path d="M165 25 L165 115 Q165 148 200 148 Q235 148 235 115 L235 25"/>
<path d="M160 280 L160 190 Q160 174 200 174 Q240 174 240 190 L240 280"/>
<path d="M172 126 Q176 141 200 141 Q224 141 228 126" stroke="ACC" stroke-width="7"/>
<path d="M168 188 Q174 181 200 181 Q226 181 232 188" stroke="ACC" stroke-width="7"/>
<ellipse cx="262" cy="118" rx="11" ry="20"/>
<path d="M262 25 L262 98" stroke-width="3"/>
<path d="M262 138 L244 220" stroke-width="3"/>''',
 "skeletal-muscle-structure-and-fibre-types": fibres(),
}

# ---------- helpers for parts 2-9 ----------
def label(x, y, t):
    return f'<text x="{x}" y="{y}" font-family="Open Sans, Arial, sans-serif" font-size="22" fill="#444" stroke="none">{t}</text>'

def axes(ylab, xlab):
    return '<path d="M50 35 L50 250 L360 250"/>' + label(22, 50, ylab) + label(345, 280, xlab)

def emg():
    import random
    rnd = random.Random(4)
    pts = []
    for x in range(30, 372, 4):
        env = 8 + 85 * math.exp(-((x - 200) / 65) ** 2)
        pts.append(f"{x},{150 + rnd.uniform(-1, 1) * env:.0f}")
    return ('<line x1="30" y1="150" x2="370" y2="150" stroke-width="2" stroke-dasharray="4 8"/>'
            f'<polyline points="{" ".join(pts)}" stroke="ACC" stroke-width="3"/>')

def ecg_beat(o):
    return (f"L{o+20} 170 Q{o+30} 150 {o+40} 170 L{o+50} 170 L{o+55} 182 L{o+63} 65 L{o+71} 198 "
            f"L{o+77} 170 L{o+95} 170 Q{o+110} 132 {o+125} 170 L{o+150} 170")

def grid():
    g = "".join(f'<line x1="{x}" y1="30" x2="{x}" y2="270"/>' for x in range(30, 380, 30))
    g += "".join(f'<line x1="30" y1="{y}" x2="370" y2="{y}"/>' for y in range(30, 280, 30))
    return f'<g stroke="#e4e4e4" stroke-width="1">{g}</g>'

def hrv():
    peaks = [55, 140, 235, 310]
    d = "M30 190"
    for p in peaks:
        d += f" L{p-6} 190 L{p} 80 L{p+6} 202 L{p+10} 190"
    d += " L370 190"
    br = "".join(f'<path d="M{a+6} 55 L{b-6} 55 M{a+6} 47 L{a+6} 63 M{b-6} 47 L{b-6} 63" stroke="ACC" stroke-width="3"/>'
                 for a, b in zip(peaks, peaks[1:]))
    return f'<path d="{d}"/>' + br

def zones():
    out = "".join(f'<rect x="{52 + i*61}" y="40" width="61" height="208" fill="ACC" fill-opacity="{0.12 + i*0.16:.2f}" stroke="none"/>' for i in range(5))
    return out + axes("", "") + '<path d="M55 225 C140 200 220 150 355 60"/>'

def periodization():
    hs = [60, 85, 110, 50, 75, 100, 125, 60, 90, 115, 140, 65]
    out = '<line x1="35" y1="250" x2="365" y2="250"/>'
    for i, h in enumerate(hs):
        acc = (i % 4 == 3)
        f = 'fill="ACC" stroke="ACC"' if acc else ''
        out += f'<rect x="{45 + i*26}" y="{250-h}" width="18" height="{h}" stroke-width="3" {f}/>'
    return out

def fatigue():
    d = "M35 240"
    tops = []
    for i in range(7):
        x = 45 + i * 45; h = 170 - i * 18
        d += f" L{x} 240 L{x} {240-h} L{x+28} {240-h} L{x+28} 240"
        tops.append((x + 14, 240 - h - 14))
    d += " L365 240"
    return (f'<path d="{d}" stroke="ACC"/>'
            f'<path d="M{tops[0][0]} {tops[0][1]} L{tops[-1][0]} {tops[-1][1]}" stroke-width="2" stroke-dasharray="4 8"/>')

def pie():
    cx, cy, r = 200, 150, 95
    def pt(deg):
        a = math.radians(deg); return f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}"
    carb = f'<path d="M{cx} {cy} L{pt(-90)} A{r} {r} 0 1 1 {pt(108)} Z" fill="ACC" stroke="ACC"/>'
    return (carb + f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<path d="M{cx} {cy} L{pt(198)} M{cx} {cy} L{pt(-90)} M{cx} {cy} L{pt(108)}"/>'
            '<path d="M55 70 L55 230 M43 70 L43 105 Q43 118 55 118 Q67 118 67 105 L67 70"/>'
            '<path d="M345 230 L345 70 Q365 95 360 150 L345 150"/>')

def beads():
    out, pts = "", []
    for i in range(9):
        x = 45 + i * 39; y = 150 + 45 * math.sin(i * 0.9)
        pts.append((x, y))
    out += '<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '" stroke-width="3"/>'
    for i, (x, y) in enumerate(pts):
        f = 'fill="ACC" stroke="ACC"' if i % 3 == 1 else 'fill="#fff"'
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" {f}/>'
    return out

def sun_snow():
    rays = "".join(f'<line x1="{90 + 38*math.cos(math.radians(a)):.0f}" y1="{110 + 38*math.sin(math.radians(a)):.0f}" '
                   f'x2="{90 + 52*math.cos(math.radians(a)):.0f}" y2="{110 + 52*math.sin(math.radians(a)):.0f}"/>' for a in range(0, 360, 45))
    snow = ""
    for a in (90, 30, 150):
        dx, dy = 38*math.cos(math.radians(a)), 38*math.sin(math.radians(a))
        snow += f'<line x1="{310-dx:.0f}" y1="{110-dy:.0f}" x2="{310+dx:.0f}" y2="{110+dy:.0f}"/>'
    return '<circle cx="90" cy="110" r="26"/>' + rays + snow

def altitude_dots():
    rows = [(235, 4), (205, 3), (175, 3), (145, 2), (115, 1), (85, 1)]
    out = ""
    for y, n in rows:
        for k in range(n):
            out += f'<circle cx="{335 + k*12 - (n-1)*6}" cy="{y}" r="4" fill="ACC" stroke="ACC" stroke-width="2"/>'
    return out

def sarcomere():
    out = ('<path d="M40 80 L40 220 M360 80 L360 220"/>'
           '<path d="M40 105 L188 105 M212 105 L360 105 M40 195 L188 195 M212 195 L360 195" stroke-width="3"/>'
           '<line x1="110" y1="150" x2="290" y2="150" stroke-width="10"/>')
    for x in range(120, 290, 22):
        if 185 < x < 215: continue
        s = -1 if x < 200 else 1
        out += (f'<path d="M{x} 144 L{x + s*12} 112 M{x} 156 L{x + s*12} 188" stroke="ACC" stroke-width="4"/>')
    return out

def motor_units():
    out = '<circle cx="70" cy="150" r="20" fill="ACC" stroke="ACC"/><path d="M90 150 L170 150"/>'
    for i, y in enumerate([70, 110, 150, 190, 230]):
        on = i % 2 == 0
        out += f'<rect x="230" y="{y-11}" width="130" height="22" rx="11" stroke-width="3" {"fill=\"ACC\"" if on else ""}/>'
        if on:
            out += f'<path d="M170 150 L230 {y}" stroke-width="3"/>'
    return out

def spindle():
    coils = "".join(f'<ellipse cx="{x}" cy="150" rx="5" ry="24" stroke="ACC" stroke-width="3"/>' for x in range(170, 236, 11))
    return ('<path d="M50 150 Q200 60 350 150 Q200 240 50 150 Z"/>'
            '<line x1="80" y1="150" x2="320" y2="150" stroke-width="3"/>' + coils +
            '<path d="M200 126 C200 90 230 60 230 25" stroke="ACC" stroke-width="3"/>')

def red_cell():
    out = '<ellipse cx="180" cy="150" rx="85" ry="55"/><ellipse cx="180" cy="150" rx="38" ry="20"/>'
    for x, y in [(310, 80), (320, 200), (70, 70), (60, 225), (250, 110)]:
        out += f'<circle cx="{x-9}" cy="{y}" r="10" fill="ACC" stroke="ACC" stroke-width="2"/><circle cx="{x+9}" cy="{y}" r="10" fill="ACC" stroke="ACC" stroke-width="2"/>'
    return out

def footprints():
    out = ""
    for x, y in [(70, 105), (210, 105), (350, 105), (140, 185), (280, 185)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="26" ry="13"/><circle cx="{x+34}" cy="{y}" r="5"/>'
    out += '<path d="M60 245 L220 245 M60 233 L60 257 M220 233 L220 257" stroke="ACC" stroke-width="4"/>'
    return out

THUMBS.update({
 # Part 2
 "the-action-potential": axes("", "t") +
   '<line x1="55" y1="170" x2="355" y2="170" stroke-width="2" stroke-dasharray="4 8"/>'
   '<path d="M55 210 L140 210 Q150 205 158 175 L172 60 Q176 50 180 62 L198 228 Q203 240 215 230 Q228 212 250 210 L355 210" stroke="ACC"/>',
 "from-nerve-signal-to-muscle-contraction": sarcomere(),
 "how-muscle-length-and-speed-affect-force": axes("F", "v") +
   '<path d="M55 55 C75 170 150 225 345 238" stroke="ACC"/>',
 "the-stretch-shortening-cycle":
   '<line x1="110" y1="232" x2="290" y2="232"/>'
   '<circle cx="200" cy="62" r="14"/>'
   '<path d="M200 78 L200 92 L175 104 L225 120 L175 136 L225 152 L175 168 L225 184 L175 200 L200 212 L200 230"/>'
   '<path d="M115 70 L115 175" marker-end="url(#ag)"/>'
   '<path d="M285 175 L285 70" stroke="ACC" marker-end="url(#aa)"/>',
 "muscle-architecture-and-ultrasound-imaging":
   '<rect x="150" y="22" width="100" height="40" rx="8"/>'
   '<path d="M40 95 L360 85 M40 210 L360 215"/>' +
   "".join(f'<path d="M{x} 210 L{x+75} {94 - (x-40)*0.03:.0f}" stroke="ACC" stroke-width="3"/>' for x in range(45, 290, 35)),
 # Part 3
 "motor-units-and-how-force-is-graded": motor_units(),
 "electromyography-explained": emg(),
 "proprioception-touch-and-reflexes": spindle(),
 "how-the-brain-controls-movement":
   '<path d="M95 150 C85 80 160 45 215 55 C290 58 330 110 310 160 C298 192 250 198 220 186 C185 200 105 200 95 150 Z"/>'
   '<path d="M140 95 C160 115 150 140 165 165 M262 85 C250 110 268 135 258 160" stroke-width="3"/>'
   '<path d="M240 192 Q240 220 275 220 Q310 218 306 178"/>'
   '<path d="M205 58 C200 110 225 160 228 285" stroke="ACC" stroke-width="5" marker-end="url(#aa)"/>',
 # Part 4
 "the-three-energy-systems": axes("", "t") +
   '<path d="M55 70 C85 70 105 200 165 245"/>'
   '<path d="M55 245 C95 100 150 95 265 242" stroke-dasharray="10 10"/>'
   '<path d="M55 245 C150 200 180 90 355 80" stroke="ACC"/>',
 "measuring-fuel-use-from-rest-to-exercise":
   '<circle cx="120" cy="125" r="58"/>'
   '<path d="M168 128 Q200 132 202 155 Q198 180 165 178" fill="ACC" stroke="ACC"/>'
   '<path d="M202 160 C245 165 250 222 290 222"/>'
   '<rect x="290" y="190" width="80" height="62" rx="6"/>'
   '<circle cx="330" cy="221" r="14" stroke-width="3"/>',
 "mechanical-efficiency-and-movement-economy": axes("", "v") +
   '<path d="M60 205 L345 70"/><path d="M60 230 L345 125" stroke="ACC"/>',
 "anaerobic-metabolism-and-lactate": axes("", "") +
   '<line x1="258" y1="40" x2="258" y2="248" stroke-width="2" stroke-dasharray="4 8"/>'
   '<path d="M55 228 C200 224 245 205 290 150 S335 55 350 42" stroke="ACC"/>',
 # Part 5
 "how-the-electrocardiogram-works": grid() +
   f'<path d="M30 170 {ecg_beat(30).replace("L", "L", 1)} {ecg_beat(180)} L370 170" stroke="ACC"/>',
 "regulating-heart-rate-and-blood-pressure":
   f'<path transform="translate(45 85) scale(6)" d="{HEART}" vector-effect="non-scaling-stroke"/>'
   '<path d="M235 190 A60 60 0 0 1 355 190"/>'
   '<path d="M245 162 L254 168 M295 130 L295 141 M345 162 L336 168" stroke-width="3"/>'
   '<path d="M295 190 L328 148" stroke="ACC" stroke-width="5"/><circle cx="295" cy="190" r="7" fill="#444"/>',
 "lung-function-and-breathing":
   '<path d="M185 112 C140 92 90 140 95 220 C100 258 150 258 175 238 C190 222 192 160 185 112 Z"/>'
   '<path d="M215 112 C260 92 310 140 305 220 C300 258 250 258 225 238 C210 222 208 160 215 112 Z"/>'
   '<path d="M200 35 L200 120 M200 120 L165 150 L150 190 M165 150 L140 160 M200 120 L235 150 L250 190 M235 150 L260 160" stroke="ACC"/>',
 "how-blood-carries-oxygen": red_cell(),
 "heart-rate-variability": hrv(),
 "maximal-oxygen-uptake-what-limits-it": axes("", "") +
   '<line x1="55" y1="66" x2="355" y2="66" stroke-width="2" stroke-dasharray="4 8"/>'
   '<path d="M55 238 L245 92 Q275 70 305 72 L355 72" stroke="ACC"/>',
 # Part 6
 "measuring-maximal-oxygen-uptake-and-training-zones": zones(),
 "estimating-aerobic-fitness-outside-the-laboratory":
   '<path d="M170 95 L175 30 L225 30 L230 95 M170 205 L175 270 L225 270 L230 205"/>'
   '<rect x="145" y="95" width="110" height="110" rx="24"/>'
   '<line x1="258" y1="140" x2="266" y2="140" stroke-width="6"/>'
   f'<path transform="translate(170 125) scale(3)" d="{HEART}" fill="ACC" stroke="ACC" vector-effect="non-scaling-stroke"/>',
 "testing-anaerobic-performance":
   '<circle cx="105" cy="200" r="50"/><circle cx="295" cy="200" r="50"/>'
   '<path d="M105 200 L180 200 L250 120 L160 120 Z M180 200 L148 100 M132 100 L168 100 M250 120 L244 95 L268 90 M250 120 L295 200"/>'
   '<circle cx="180" cy="200" r="13" fill="ACC" stroke="ACC"/><path d="M180 200 L196 226" stroke="ACC" stroke-width="5"/>',
 "testing-strength-and-power":
   '<line x1="50" y1="140" x2="350" y2="140" stroke-width="6"/>'
   '<rect x="78" y="85" width="18" height="110" rx="4"/><rect x="100" y="100" width="12" height="80" rx="3"/>'
   '<rect x="304" y="85" width="18" height="110" rx="4"/><rect x="288" y="100" width="12" height="80" rx="3"/>'
   '<path d="M200 260 L200 175" stroke="ACC" stroke-width="6" marker-end="url(#aa)"/>',
 # Part 7
 "training-principles-and-supercompensation":
   '<line x1="35" y1="150" x2="365" y2="150" stroke-width="2" stroke-dasharray="4 8"/>'
   '<path d="M35 150 L90 150 C120 150 130 222 170 222 C220 222 230 92 280 96 C320 100 330 150 365 150" stroke="ACC"/>',
 "acute-responses-to-strength-training":
   '<path d="M150 50 L150 185 L265 112" stroke-width="10"/>'
   '<ellipse cx="172" cy="122" rx="18" ry="46" fill="ACC" stroke="ACC"/>'
   '<path d="M248 86 L282 138" stroke-width="5"/>'
   '<circle cx="245" cy="81" r="15" fill="#444"/><circle cx="285" cy="143" r="15" fill="#444"/>',
 "neural-and-muscular-adaptations-to-strength-training": axes("", "t") +
   '<path d="M55 245 C200 240 250 130 355 80"/>'
   '<path d="M55 240 C90 140 140 130 355 138" stroke="ACC"/>',
 "muscle-hypertrophy":
   '<circle cx="100" cy="150" r="42"/>'
   '<path d="M160 150 L210 150" marker-end="url(#ag)"/>'
   '<circle cx="295" cy="150" r="75" fill="ACC" stroke="ACC"/><circle cx="295" cy="150" r="75"/>',
 "periodization-and-load-monitoring": periodization(),
 "endurance-training-adaptations":
   '<ellipse cx="200" cy="150" rx="140" ry="75"/><ellipse cx="200" cy="150" rx="122" ry="58" stroke-width="3"/>'
   '<path d="M95 150 L115 110 L135 190 L155 110 L175 190 L195 110 L215 190 L235 110 L255 190 L275 110 L295 190 L305 150" stroke="ACC"/>',
 "fatigue-central-and-peripheral": fatigue(),
 # Part 8
 "energy-and-macronutrient-needs-of-athletes": pie(),
 "protein-and-muscle-protein-synthesis": beads(),
 "exercise-in-heat-and-cold": sun_snow() +
   '<rect x="185" y="45" width="30" height="160" rx="15"/><circle cx="200" cy="228" r="28" fill="#fff"/>'
   '<line x1="200" y1="225" x2="200" y2="110" stroke="ACC" stroke-width="10"/><circle cx="200" cy="228" r="18" fill="ACC" stroke="ACC"/>',
 "altitude-physiology-and-training":
   '<path d="M25 250 L135 70 L195 150 L235 105 L310 250 Z"/>'
   '<path d="M110 111 L135 70 L160 103 L148 96 L135 108 L122 96 Z" fill="#444"/>' + altitude_dots(),
 # Part 9
 "video-motion-analysis":
   '<rect x="25" y="110" width="70" height="50" rx="6"/><path d="M95 125 L118 112 L118 158 L95 145"/>'
   '<path d="M120 135 L225 55 M120 135 L215 260" stroke-width="2" stroke-dasharray="4 8"/>'
   '<circle cx="262" cy="62" r="16"/>'
   '<path d="M261 78 L256 160 M258 95 L292 125 L300 162 M256 160 L278 210 L272 255 M256 160 L236 210 L220 250"/>' +
   "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="ACC" stroke="ACC" stroke-width="2"/>'
           for x, y in [(258, 95), (292, 125), (256, 160), (278, 210), (272, 255), (236, 210)]),
 "force-plates-and-inverse-dynamics":
   '<rect x="60" y="210" width="280" height="32" rx="4"/>'
   '<path d="M172 40 L176 168 Q158 186 160 208 L272 208 Q270 190 226 178 L212 40"/>'
   '<circle cx="194" cy="172" r="7" fill="#444"/>'
   '<path d="M218 208 L246 75" stroke="ACC" stroke-width="5" marker-end="url(#aa)"/>',
 "gait-analysis": footprints(),
 "inertial-sensors-and-wearables":
   '<path d="M140 120 L250 120 L250 200 L140 200 Z M140 120 L170 95 L280 95 L250 120 M280 95 L280 175 L250 200"/>'
   '<path d="M195 160 L345 160 M195 160 L195 30 M195 160 L105 250" stroke="ACC" marker-end="url(#aa)"/>'
   '<path d="M165 55 A30 11 0 1 0 225 55" stroke-width="3" marker-end="url(#ag)"/>',
})

def slug(t):
    t = t.lower().replace("'", "").replace("–", "-")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def main():
    for n, (part, topics) in enumerate(PARTS, 1):
        for title, _ in topics:
            s = slug(title)
            if s in THUMBS and os.path.isdir(f"posts/{s}"):
                svg = TEMPLATE.replace("BODY", THUMBS[s].strip()).replace("ACC", COLORS[n - 1])
                open(f"posts/{s}/thumb.svg", "w").write(svg)
    idx = open("index.html").read()
    def add_img(m):
        s, block = m.group(1), m.group(0)
        if "blogikuva" in block or not os.path.exists(f"posts/{s}/thumb.svg"):
            return block
        title = re.search(r"<h3>(.*?)</h3>", block).group(1)
        return block.replace('<div class="blogi-ikkuna">\n',
            f'<div class="blogi-ikkuna">\n              <img class="blogikuva" src="posts/{s}/thumb.svg" alt="{title}">\n', 1)
    idx = re.sub(r'<a href="posts/([^/]+)/index.html">.*?</a>', add_img, idx, flags=re.S)
    open("index.html", "w").write(idx)

if __name__ == "__main__":
    main()
