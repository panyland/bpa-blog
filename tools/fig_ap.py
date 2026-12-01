"""Action potential figure: membrane potential over time with phases and refractory periods.
Run from the repo root: python3 tools/fig_ap.py  ->  posts/the-action-potential/fig-2.svg
Schematic nerve action potential (ms, mV)."""

OUT = 'posts/the-action-potential/fig-2.svg'
ACC = '#c46f6f'

PTS = [(0, -70), (0.8, -70), (1.05, -64), (1.2, -55), (1.32, -20), (1.48, 30), (1.65, 12),
       (1.95, -40), (2.25, -74), (2.6, -81), (3.2, -77), (4.2, -71), (5.0, -70)]
T_END, V_MIN, V_MAX = 5.0, -100, 45
T_THR, T_ABS, T_REL = 1.2, 2.2, 3.6   # threshold crossing, end of absolute and relative refractory


def pchip(pts, t):
    """Monotone cubic interpolation (no overshoot)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    n = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0.0] * (n - 2) + [d[-1]]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = max(k for k in range(n - 1) if xs[k] <= t) if t < xs[-1] else n - 2
    s = (t - xs[i]) / h[i]
    h00, h10, h01, h11 = 2*s**3 - 3*s**2 + 1, s**3 - 2*s**2 + s, -2*s**3 + 3*s**2, s**3 - s**2
    return h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1]


X0, X1, YB, YT = 95, 590, 330, 70
X = lambda t: X0 + (X1 - X0) * t / T_END
Y = lambda v: YB - (YB - YT) * (v - V_MIN) / (V_MAX - V_MIN)

ts = [i * 0.005 for i in range(int(T_END / 0.005) + 1)]
curve = 'M' + ' L'.join(f'{X(t):.1f},{Y(pchip(PTS, t)):.1f}' for t in ts)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 370" width="620" height="370">
<defs>
<marker id="ag" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker>
</defs>
<rect width="620" height="370" fill="#fff"/>
<!-- refractory periods -->
<rect x="{X(T_THR):.1f}" y="{YT - 20}" width="{X(T_ABS) - X(T_THR):.1f}" height="{YB - YT + 20}" fill="{ACC}" fill-opacity="0.32"/>
<rect x="{X(T_ABS):.1f}" y="{YT - 20}" width="{X(T_REL) - X(T_ABS):.1f}" height="{YB - YT + 20}" fill="{ACC}" fill-opacity="0.12"/>
<!-- reference lines, axes, curve -->
<g fill="none" stroke-linecap="round">
<line x1="{X0}" y1="{Y(0):.1f}" x2="{X1}" y2="{Y(0):.1f}" stroke="#ccc" stroke-width="1.5"/>
<line x1="{X0}" y1="{Y(-55):.1f}" x2="{X1}" y2="{Y(-55):.1f}" stroke="#444" stroke-width="2" stroke-dasharray="8 6"/>
<line x1="{X0}" y1="{Y(-70):.1f}" x2="{X1}" y2="{Y(-70):.1f}" stroke="#999" stroke-width="2" stroke-dasharray="3 5"/>
<line x1="{X0}" y1="{YB}" x2="{X1 + 10}" y2="{YB}" stroke="#444" stroke-width="2.5" marker-end="url(#ag)"/>
<line x1="{X0}" y1="{YB}" x2="{X0}" y2="{YT - 30}" stroke="#444" stroke-width="2.5" marker-end="url(#ag)"/>
<path d="{curve}" stroke="#444" stroke-width="3.5" stroke-linejoin="round"/>
</g>
<g font-family="Open Sans, sans-serif" font-size="14" fill="#444">
<text x="{X0 - 8}" y="{Y(30) + 5:.1f}" text-anchor="end">+30</text>
<text x="{X0 - 8}" y="{Y(0) + 5:.1f}" text-anchor="end">0</text>
<text x="{X0 - 8}" y="{Y(-55) + 5:.1f}" text-anchor="end">−55</text>
<text x="{X0 - 8}" y="{Y(-70) + 10:.1f}" text-anchor="end">−70</text>
<text x="{X0 - 8}" y="{YT - 32}" text-anchor="end">mV</text>
{''.join(f'<line x1="{X(t):.1f}" y1="{YB}" x2="{X(t):.1f}" y2="{YB + 6}" stroke="#444" stroke-width="2"/><text x="{X(t):.1f}" y="{YB + 24}" text-anchor="middle">{t}</text>' for t in range(1, 5))}
<text x="{X1 + 10}" y="{YB + 24}" text-anchor="end">Time (ms)</text>
<text x="{X1 - 4}" y="{Y(-55) - 8:.1f}" text-anchor="end">threshold</text>
<text x="{X1 - 4}" y="{Y(-70) + 20:.1f}" text-anchor="end">resting potential</text>
<text x="{X(1.25) - 8:.1f}" y="{Y(5):.1f}" text-anchor="end" font-weight="600">depolarisation</text>
<text x="{X(1.9) + 10:.1f}" y="{Y(5):.1f}" font-weight="600">repolarisation</text>
<text x="{X(2.6):.1f}" y="{Y(-81) + 26:.1f}" text-anchor="middle">after-hyperpolarisation</text>
<text x="{(X(T_THR) + X(T_ABS)) / 2:.1f}" y="{YT - 28}" text-anchor="middle" font-size="13">absolute</text>
<text x="{(X(T_ABS) + X(T_REL)) / 2:.1f}" y="{YT - 28}" text-anchor="middle" font-size="13">relative</text>
<text x="{(X(T_THR) + X(T_REL)) / 2:.1f}" y="{YT - 46}" text-anchor="middle" font-size="13">refractory period</text>
</g>
</svg>
'''
open(OUT, 'w').write(svg)
print(OUT)
