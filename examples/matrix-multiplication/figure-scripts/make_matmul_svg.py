#!/usr/bin/env python3
"""Draw the figures of the matrix-multiplication deck into ../media/.

    python examples/matrix-multiplication/figure-scripts/make_matmul_svg.py

Runs from any folder. Writes:
  matmul-step-11.svg ... matmul-step-32.svg  one frame per cell of C = A x B
  steps.md                                   the six steps of the deck: each frame, with the
                                             arithmetic under it as a formula and a caption,
                                             wrapped in one fragment so they change together
  shapes-AB.svg                              A (3x4) times B (4x2): defined
  shapes-BA.svg                              B (4x2) times A (3x4): not defined

All six step frames share one layout, so when the deck stacks them the matrices
stay put and only the highlight moves. The arithmetic is not in the SVG: it is a
LaTeX formula in steps.md, so it can be selected and is typeset like the rest of the
deck. Its colors come from the same constants as the figure. The numbers in C are computed here, not typed.
"""
from pathlib import Path

MEDIA = Path(__file__).resolve().parent.parent / 'media'

A = [[1, 2, 0, 1],
     [3, 1, 2, 0],
     [0, 4, 1, 2]]
B = [[2, 1],
     [0, 3],
     [1, 0],
     [4, 2]]
C = [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(2)] for i in range(3)]

INK, MUTED = '#1B2A41', '#9AA3B2'
ORANGE, ORANGE_BG = '#C2600A', '#FFE0BF'      # rows of A
BLUE, BLUE_BG = '#1F63C6', '#CFE2FF'          # columns of B
GREEN, GREEN_BG = '#228B4E', '#BFE8CC'        # cells of C
RED = '#C62828'
FONT = "font-family=\"Segoe UI, Arial, sans-serif\""
# Matrix names and sizes are set the way a maths text sets them: a serif face, the name in italics.
MATH_FONT = 'font-family="Cambria Math, Cambria, STIX Two Math, Times New Roman, serif"'


def name_and_size(name, rows, cols, rows_fill=None, cols_fill=None):
    """Markup for "A: 3 × 4" inside a <text>: italic name, a colon, the size in the given colors."""
    r = f' fill="{rows_fill}"' if rows_fill else ''
    c = f' fill="{cols_fill}"' if cols_fill else ''
    # dx pushes the colon away from the italic letter, whose slant would otherwise touch it
    return (f'<tspan font-style="italic">{name}</tspan><tspan dx="4">:</tspan> '
            f'<tspan{r}>{rows}</tspan> × <tspan{c}>{cols}</tspan>')

CW, CH = 104, 82          # cell width and height
PAD = 26                  # space between a bracket and the numbers


def svg(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" {FONT}>\n{body}\n</svg>\n')


def brackets(x, y, w, h):
    """Left and right square brackets around a w x h block starting at x, y."""
    a, b = x, x + w
    return (f'<path d="M{a + 14},{y} H{a} V{y + h} H{a + 14}" fill="none" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{b - 14},{y} H{b} V{y + h} H{b - 14}" fill="none" stroke="{INK}" stroke-width="5"/>')


def number(x, y, text, fill=INK, weight='400', size=50):
    return (f'<text x="{x}" y="{y + 15}" font-size="{size}" {MATH_FONT} font-weight="{weight}" '
            f'text-anchor="middle" fill="{fill}">{text}</text>')


def step_frame(ci, cj):
    """One frame: row ci of A, column cj of B, and the cell (ci, cj) of C."""
    aw, bw, cw = 4 * CW + 2 * PAD, 2 * CW + 2 * PAD, 2 * CW + 2 * PAD
    gap = 90
    total = aw + gap + bw + gap + cw
    ax = (1680 - total) // 2
    bx = ax + aw + gap
    cx = bx + bw + gap
    mid = 270                                    # vertical centre of all three
    ay, by, cy = mid - 3 * CH // 2, mid - 4 * CH // 2, mid - 3 * CH // 2
    out = []

    # labels
    for x, w, text in ((ax, aw, name_and_size('A', 3, 4)), (bx, bw, name_and_size('B', 4, 2)),
                       (cx, cw, name_and_size('C', 3, 2))):
        out.append(f'<text x="{x + w // 2}" y="62" font-size="44" {MATH_FONT} '
                   f'text-anchor="middle" fill="{MUTED}">{text}</text>')
    out.append(f'<text x="{ax + aw + gap // 2}" y="{mid + 14}" font-size="60" {MATH_FONT} text-anchor="middle" fill="{INK}">×</text>')
    out.append(f'<text x="{bx + bw + gap // 2}" y="{mid + 14}" font-size="60" {MATH_FONT} text-anchor="middle" fill="{INK}">=</text>')

    # highlight bands, drawn first so the numbers sit on top
    out.append(f'<rect x="{ax + 8}" y="{ay + ci * CH + 4}" width="{aw - 16}" height="{CH - 8}" rx="14" '
               f'fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="3"/>')
    out.append(f'<rect x="{bx + PAD + cj * CW + 6}" y="{by + 8}" width="{CW - 12}" height="{4 * CH - 16}" rx="14" '
               f'fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="3"/>')
    out.append(f'<rect x="{cx + PAD + cj * CW + 6}" y="{cy + ci * CH + 4}" width="{CW - 12}" height="{CH - 8}" rx="14" '
               f'fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="3"/>')

    out.append(brackets(ax, ay, aw, 3 * CH))
    out.append(brackets(bx, by, bw, 4 * CH))
    out.append(brackets(cx, cy, cw, 3 * CH))

    for i in range(3):
        for k in range(4):
            on = i == ci
            out.append(number(ax + PAD + k * CW + CW // 2, ay + i * CH + CH // 2, A[i][k],
                              ORANGE if on else INK, '700' if on else '400'))
    for k in range(4):
        for j in range(2):
            on = j == cj
            out.append(number(bx + PAD + j * CW + CW // 2, by + k * CH + CH // 2, B[k][j],
                              BLUE if on else INK, '700' if on else '400'))
    for i in range(3):
        for j in range(2):
            x, y = cx + PAD + j * CW + CW // 2, cy + i * CH + CH // 2
            if (i, j) == (ci, cj):
                out.append(number(x, y, C[i][j], GREEN, '700'))
            elif (i, j) < (ci, cj):               # already computed in an earlier frame
                out.append(number(x, y, C[i][j]))
            else:
                out.append(number(x, y, '?', MUTED))

    return svg(1680, 470, '\n'.join(out))


def steps_markdown():
    """The six steps as Markdown: frame, formula and caption in one fragment each."""
    def tex(color, body):
        # \color{#hex}{body}, with the braces around the body: that form works in MathJax 2 and later.
        # {\color{#hex} body} does not work in MathJax 2, which Quarto's reveal.js output has loaded
        # from a CDN (2.7.9 here, for Quarto 1.10). The version depends on Quarto and on the deck's
        # html-math-method, so if a formula shows as red error text, check which MathJax the page loads.
        return '\\color{%s}{%s}' % (color, body)

    blocks = []
    for i in range(3):
        for j in range(2):
            terms = ' + '.join(f'{tex(ORANGE, A[i][k])} \\cdot {tex(BLUE, B[k][j])}' for k in range(4))
            fragment = 'fragment' if (i, j) == (2, 1) else 'fragment fade-in-then-out'   # the last one stays
            blocks.append(
                f'::: {{.step .{fragment.replace(" ", " .")}}}\n'
                f'![](media/matmul-step-{i + 1}{j + 1}.svg)\n\n'
                f'$$c_{{{i + 1}{j + 1}}} = {terms} = {tex(GREEN, "\\mathbf{" + str(C[i][j]) + "}")}$$\n\n'
                f'[row {i + 1} of A]{{.a}} times [column {j + 1} of B]{{.b}}\n'
                ':::\n')
    return '\n'.join(blocks)


def grid(x, y, rows, cols, u, fill, stroke):
    """A rows x cols block of unit squares with its top-left corner at x, y."""
    parts = [f'<rect x="{x}" y="{y}" width="{cols * u}" height="{rows * u}" rx="8" fill="{fill}" '
             f'stroke="{stroke}" stroke-width="4"/>']
    for r in range(1, rows):
        parts.append(f'<line x1="{x}" x2="{x + cols * u}" y1="{y + r * u}" y2="{y + r * u}" stroke="{stroke}" stroke-width="1.5" opacity=".45"/>')
    for c in range(1, cols):
        parts.append(f'<line y1="{y}" y2="{y + rows * u}" x1="{x + c * u}" x2="{x + c * u}" stroke="{stroke}" stroke-width="1.5" opacity=".45"/>')
    return ''.join(parts)


def shapes(first, second, label1, label2):
    """first, second: (rows, cols). Draws first x second = product, defined or not."""
    u = 62
    (r1, c1), (r2, c2) = first, second
    ok = c1 == r2
    gap = 110
    w1, w2 = c1 * u, c2 * u
    w3 = (c2 if ok else 2) * u
    total = w1 + gap + w2 + gap + w3
    x1 = (1680 - total) // 2
    x2 = x1 + w1 + gap
    x3 = x2 + w2 + gap
    mid = 175
    out = []

    def block(x, rows, cols, fill, stroke, label, dims, dim_colors):
        top = mid - rows * u // 2
        out.append(grid(x, top, rows, cols, u, fill, stroke))
        out.append(f'<text x="{x + cols * u // 2}" y="{mid + rows * u // 2 + 52}" font-size="46" {MATH_FONT} '
                   f'text-anchor="middle" fill="{INK}">'
                   f'{name_and_size(label, dims[0], dims[1], dim_colors[0], dim_colors[1])}</text>')

    inner = ORANGE if ok else RED
    block(x1, r1, c1, '#FFFFFF', INK, label1, (r1, c1), (INK, inner))
    block(x2, r2, c2, '#FFFFFF', INK, label2, (r2, c2), (inner, INK))
    out.append(f'<text x="{x1 + w1 + gap // 2}" y="{mid + 14}" font-size="56" {MATH_FONT} text-anchor="middle" fill="{INK}">×</text>')
    out.append(f'<text x="{x2 + w2 + gap // 2}" y="{mid + 14}" font-size="56" {MATH_FONT} text-anchor="middle" fill="{INK}">=</text>')
    if ok:
        block(x3, r1, c2, GREEN_BG, GREEN, 'C', (r1, c2), (GREEN, GREEN))
    else:
        top = mid - 2 * u // 2
        out.append(f'<rect x="{x3}" y="{top}" width="{w3}" height="{2 * u}" rx="8" fill="none" stroke="{RED}" '
                   f'stroke-width="4" stroke-dasharray="14 10"/>')
        out.append(f'<text x="{x3 + w3 // 2}" y="{mid + 22}" font-size="66" text-anchor="middle" fill="{RED}">✗</text>')
        out.append(f'<text x="{x3 + w3 // 2}" y="{mid + 2 * u // 2 + 50}" font-size="38" font-weight="700" '
                   f'text-anchor="middle" fill="{RED}">not defined</text>')
    return svg(1680, 380, '\n'.join(out))


def main():
    MEDIA.mkdir(exist_ok=True)
    for i in range(3):
        for j in range(2):
            (MEDIA / f'matmul-step-{i + 1}{j + 1}.svg').write_text(step_frame(i, j), encoding='utf-8')
    (MEDIA / 'steps.md').write_text(steps_markdown(), encoding='utf-8')
    (MEDIA / 'shapes-AB.svg').write_text(shapes((3, 4), (4, 2), 'A', 'B'), encoding='utf-8')
    (MEDIA / 'shapes-BA.svg').write_text(shapes((4, 2), (3, 4), 'B', 'A'), encoding='utf-8')
    print('C =', C)


if __name__ == '__main__':
    main()
