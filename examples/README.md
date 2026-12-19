# Example decks

Three small reveal.js decks that show what Quarto, a few Python scripts and Claude Code can do together.
Each folder is self-contained: the deck (`.md`), its theme (`.scss`), the scripts that draw its figures
(`figure-scripts/`) and the figures themselves (`media/`).

| Folder | Language | Theme | What it shows |
|---|---|---|---|
| `matrix-multiplication/` | English | "Paper": light, three accent colors | A 3×4 matrix times a 4×2 matrix, one result cell per click, with the row and the column highlighted |
| `slope/` | Hebrew | "Chalkboard": dark, chalk colors | A secant line turning into the tangent as *h* shrinks, with a table of slopes and right-to-left math |
| `knesset/` | Hebrew | "Blue flow": shades of blue, gradients | 120 seats that move and recolor from one slide to the next (auto-animate), cards that rise in |

Decks are written as `.md`, not `.qmd`: GitHub shows them nicely and Quarto renders them the same way.
(GitHub ignores the YAML header and shows the `{.fragment}` attributes as plain text; that is the trade-off.)

## Render

From the repository root:

```powershell
python render.py examples/matrix-multiplication/matrix-multiplication.md --to revealjs
python render.py examples/slope/slope.md --to revealjs
python render.py examples/knesset/knesset.md --to revealjs
```

Each command writes an `.html` file next to the deck; open it in a browser. The `.html` files are not committed.

## Redraw the figures

The figures are generated, so a change of numbers or colors means editing a script and running it again:

```powershell
python examples/matrix-multiplication/figure-scripts/make_matmul_svg.py
python examples/slope/figure-scripts/make_slope_svg.py
python examples/knesset/figure-scripts/make_seats.py
```

## Click to advance

Every deck loads `templates/click-next.html`, so a click anywhere on a slide goes to the next step, as the
space bar does. It is not reveal.js's default. Remove the `include-after-body` line from a deck to turn it off.
