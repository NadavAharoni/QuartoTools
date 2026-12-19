#!/usr/bin/env python3
"""Write the two seating charts of the Knesset deck into ../media/.

    python examples/knesset/figure-scripts/make_seats.py

Runs from any folder. Each file is a block of raw HTML that the deck pulls in with
{{< include media/seats-all.md >}}: 120 round seats in a half circle, six rows deep.
The seat with number n has data-id="s<n>" in both files, so reveal.js auto-animate
moves and recolors every seat from the first chart to the second.

  seats-all.md   large, all seats one color, the number 120 in the middle
  seats-61.md    small, the first 61 seats (by angle) in the bright color, then 61 in the middle

The 120 seats are real numbers: the Knesset has 120 members, and 61 is a majority.
"""
import math
from pathlib import Path

MEDIA = Path(__file__).resolve().parent.parent / 'media'
COUNTS = [12, 15, 18, 22, 25, 28]            # seats per row, inner to outer; sum = 120
assert sum(COUNTS) == 120


def seat_positions(outer, inner_ratio=0.5):
    """Seat centres (x, y) of the half circle, ordered by angle from one end to the other."""
    seats = []
    for row, count in enumerate(COUNTS):
        r = outer * (inner_ratio + (1 - inner_ratio) * row / (len(COUNTS) - 1))
        for i in range(count):
            angle = math.pi * (1 - i / (count - 1))        # pi .. 0
            seats.append((angle, r * math.cos(angle), r * math.sin(angle)))
    seats.sort(key=lambda s: -s[0])                         # from the end at angle pi to 0
    return seats


def chart(outer, dot, coalition, label, size):
    pad = dot
    width = int(2 * outer + 2 * pad)
    height = int(outer + 2 * pad)
    cx, cy = width / 2, outer + pad
    lines = [f'<div class="hemi" data-id="hemi" style="width:{width}px;height:{height}px">']
    for n, (_, dx, dy) in enumerate(seat_positions(outer), start=1):
        cls = 'seat' + ('' if coalition is None else (' in' if n <= coalition else ' out'))
        lines.append(f'<div class="{cls}" data-id="s{n}" style="left:{cx + dx - dot / 2:.1f}px;'
                     f'top:{cy - dy - dot / 2:.1f}px;width:{dot}px;height:{dot}px"></div>')
    lines.append(f'<div class="hemi-num" data-id="num" style="font-size:{size}px">{label}</div>')
    lines.append('</div>')
    return '```{=html}\n' + '\n'.join(lines) + '\n```\n'


def main():
    MEDIA.mkdir(exist_ok=True)
    (MEDIA / 'seats-all.md').write_text(chart(440, 30, None, '120', 150), encoding='utf-8')
    (MEDIA / 'seats-61.md').write_text(chart(330, 22, 61, '61', 120), encoding='utf-8')


if __name__ == '__main__':
    main()
