#!/usr/bin/env python3
"""Draw the figures of the slope deck into ../media/.

    python examples/slope/figure-scripts/make_slope_svg.py

Runs from any folder. Writes:
  line-slope.svg                a straight line with its rise and run
  secant-0.svg ... secant-5.svg the secant of f(x) = x^2 through P = (1, 1) and
                                Q = (1 + h, f(1 + h)) for h = 1.5, 1, 0.5, 0.25, 0.1,
                                then the tangent at P. A table at the side collects the slopes.

Every number in the figures is computed here. The strokes are light, for a dark slide.
"""
from pathlib import Path

MEDIA = Path(__file__).resolve().parent.parent / 'media'

CHALK, DIM = '#F2F0E6', '#8C9A94'
BLUE, PINK, YELLOW, GREEN = '#8EC9FF', '#FF9AA2', '#F5D76E', '#9BE3A5'
FONT = 'font-family="Gisha, Segoe UI, Arial, sans-serif"'


def f(x):
    return x * x


def svg(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" {FONT}>\n{body}\n</svg>\n')


def text(x, y, s, size=34, fill=CHALK, anchor='middle', weight='400', rtl=False):
    d = ' direction="rtl"' if rtl else ''
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}"{d}>{s}</text>')


def line_slope():
    """y = x/2 + 1 between x = 1 and x = 5, with the rise and run of that stretch."""
    ox, oy, ux, uy = 90, 480, 120, 120              # origin and pixels per unit
    X = lambda x: ox + ux * x
    Y = lambda y: oy - uy * y
    g = lambda x: x / 2 + 1
    x0, x1 = 1, 5
    out = [f'<line x1="{ox}" y1="{oy}" x2="{ox + 6.3 * ux}" y2="{oy}" stroke="{CHALK}" stroke-width="3"/>',
           f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - 4.2 * uy}" stroke="{CHALK}" stroke-width="3"/>',
           f'<line x1="{X(0)}" y1="{Y(g(0))}" x2="{X(6)}" y2="{Y(g(6))}" stroke="{BLUE}" stroke-width="7"/>',
           # the triangle: run along the bottom, rise up the right side
           f'<path d="M{X(x0)},{Y(g(x0))} H{X(x1)} V{Y(g(x1))}" fill="none" stroke="{YELLOW}" '
           f'stroke-width="5" stroke-dasharray="14 9"/>',
           f'<circle cx="{X(x0)}" cy="{Y(g(x0))}" r="11" fill="{PINK}"/>',
           f'<circle cx="{X(x1)}" cy="{Y(g(x1))}" r="11" fill="{PINK}"/>',
           text((X(x0) + X(x1)) / 2, Y(g(x0)) + 56, f'Δx = {x1 - x0}', 40, YELLOW),
           text(X(x1) + 20, (Y(g(x0)) + Y(g(x1))) / 2 + 14, f'Δy = {g(x1) - g(x0):g}', 40, YELLOW, 'start')]
    return svg(980, 560, '\n'.join(out))


def secant_frame(k):
    """Frames 0-4: the secant for the k-th value of h. Frame 5: the tangent."""
    hs = [1.5, 1, 0.5, 0.25, 0.1]
    ox, oy, ux, uy = 110, 650, 250, 88            # origin and pixels per unit of x and y
    X = lambda x: ox + ux * x
    Y = lambda y: oy - uy * y
    px = 1.0
    py = f(px)
    out = ['<defs><clipPath id="plot">'
           f'<rect x="{ox}" y="{oy - 7 * uy}" width="{3 * ux}" height="{7 * uy}"/></clipPath></defs>']

    # axes and ticks
    out.append(f'<line x1="{ox}" y1="{oy}" x2="{X(3.15)}" y2="{oy}" stroke="{CHALK}" stroke-width="3"/>')
    out.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{Y(7.2)}" stroke="{CHALK}" stroke-width="3"/>')
    for t in (1, 2, 3):
        out.append(text(X(t), oy + 40, t, 28, DIM))
    for t in (2, 4, 6):
        out.append(text(ox - 18, Y(t) + 10, t, 28, DIM, 'end'))

    # the curve
    pts = ' '.join(f'{X(i / 50):.1f},{Y(f(i / 50)):.1f}' for i in range(0, 151))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linejoin="round"/>')

    if k < 5:
        h = hs[k]
        qx = px + h
        qy = f(qx)
        m = (qy - py) / h
        # secant, extended across the plot
        out.append(f'<g clip-path="url(#plot)"><line x1="{X(0)}" y1="{Y(py + m * (0 - px))}" '
                   f'x2="{X(3)}" y2="{Y(py + m * (3 - px))}" stroke="{PINK}" stroke-width="6"/></g>')
        # the legs of the triangle: h along, then up
        out.append(f'<path d="M{X(px)},{Y(py)} H{X(qx)} V{Y(qy)}" fill="none" stroke="{YELLOW}" '
                   f'stroke-width="4" stroke-dasharray="10 8"/>')
        out.append(text((X(px) + X(qx)) / 2, Y(py) + 40, 'h', 34, YELLOW))
        out.append(f'<circle cx="{X(qx)}" cy="{Y(qy)}" r="11" fill="{PINK}"/>')
        out.append(text(X(qx) + 22, Y(qy) - 16, 'Q', 34, PINK, 'start'))
    else:
        m = 2 * px
        out.append(f'<g clip-path="url(#plot)"><line x1="{X(0)}" y1="{Y(py + m * (0 - px))}" '
                   f'x2="{X(3)}" y2="{Y(py + m * (3 - px))}" stroke="{YELLOW}" stroke-width="7"/></g>')
    out.append(f'<circle cx="{X(px)}" cy="{Y(py)}" r="12" fill="{YELLOW}"/>')
    out.append(text(X(px) - 16, Y(py) - 20, 'P', 34, YELLOW, 'end'))
    out.append(text(X(0.3), Y(6.2), 'f(x) = x²', 40, BLUE, 'start'))

    # table of slopes, one more row in every frame
    tx = 1010
    out.append(text(tx + 470, 90, 'שיפוע החותך', 40, CHALK, 'middle', '700', rtl=True))
    out.append(text(tx + 110, 90, 'h', 40, CHALK, 'middle', '700'))
    out.append(f'<line x1="{tx}" y1="115" x2="{tx + 620}" y2="115" stroke="{DIM}" stroke-width="2"/>')
    for r in range(min(k, 4) + 1):
        y = 190 + r * 78
        cur = r == k
        if cur:
            out.append(f'<rect x="{tx - 10}" y="{y - 52}" width="640" height="70" rx="14" '
                       f'fill="{PINK}" fill-opacity=".22" stroke="{PINK}" stroke-width="3"/>')
        out.append(text(tx + 110, y, f'{hs[r]:g}', 44, PINK if cur else CHALK))
        out.append(text(tx + 470, y, f'{(f(px + hs[r]) - py) / hs[r]:g}', 44, PINK if cur else CHALK))
    if k == 5:
        y = 190 + 5 * 78
        out.append(f'<rect x="{tx - 10}" y="{y - 52}" width="640" height="70" rx="14" '
                   f'fill="{YELLOW}" fill-opacity=".2" stroke="{YELLOW}" stroke-width="3"/>')
        out.append(text(tx + 110, y, 'h → 0', 44, YELLOW))
        out.append(text(tx + 470, y, '2', 52, YELLOW, 'middle', '700'))
        out.append(text(tx + 470, y + 90, 'המשיק ב-P', 38, YELLOW, 'middle', rtl=True))
    return svg(1680, 720, '\n'.join(out))


def main():
    MEDIA.mkdir(exist_ok=True)
    (MEDIA / 'line-slope.svg').write_text(line_slope(), encoding='utf-8')
    for k in range(6):
        (MEDIA / f'secant-{k}.svg').write_text(secant_frame(k), encoding='utf-8')


if __name__ == '__main__':
    main()
