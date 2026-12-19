# Instructions for AI coding assistants

This file is read by Claude Code (through `CLAUDE.md`) and by any other assistant that reads `AGENTS.md`.
It holds rules that apply to everyone. Personal preferences, such as how much text a slide should hold,
belong in the user's own project files, and `prompts/` has ready-made requests to start from.

## What this repository is

Tools for writing documents and slide decks in [Quarto](https://quarto.org), with Hebrew and right-to-left
text handled correctly. `README.md` describes each tool, `hebrew-in-quarto.md` explains why they exist,
and `examples/` has three finished decks to copy from.

## Files and rendering

- Write documents and slides as **`.md`, not `.qmd`**. GitHub shows `.md` nicely and Quarto renders it the same way.
- Render with `render.py`, not bare `quarto render`. It also rasterizes SVG figures for Word and runs Quarto
  from the project root, so the project's `_quarto.yml` applies:

  ```powershell
  python render.py path/to/deck.md --to revealjs
  python render.py path/to/document.md --to docx
  ```

- Rendered output (`.html`, `.docx`, `.pdf`, `*_files/`) is git-ignored. Do not commit it unless asked.
- Slides are reveal.js. To look at a rendered deck in a browser, serve its folder over HTTP
  (`python -m http.server`) and open `http://127.0.0.1:<port>/...`. Opened as a plain file, the page
  loses its `_files/` folder and shows nothing. Stop the server when finished.
- Python is `python` (3.12 or newer). The only package the tools need is Pillow.
- Commit only when asked. Use the repository's own git identity.

## Hebrew and right-to-left

- A Hebrew document sets `lang: he-IL` and `dir: rtl`. The tag must be `he-IL`, not `he`: with the bare
  tag Word loses the Hebrew font (`upstream/pandoc-issue-lang-bidi.md`).
- Keep quotes as typed: `from: markdown-smart`. Smart quotes are wrong in Hebrew (`ז"ל`, `גב'`).
- An English deck in a Hebrew project must say `lang: en`, `dir: ltr` and `from: markdown`, because the
  project's `_quarto.yml` defaults to Hebrew.
- In reveal.js, `rtl: true` makes the library reset heading fonts with the selector `.reveal.rtl .slides ...`.
  A theme that styles headings must use that same prefix, or its rule loses.
- Math stays left to right inside a right-to-left deck. MathJax handles it; do not retype formulas as text.
- **In SVG, Hebrew text flips the meaning of `text-anchor`.** With `direction="rtl"`, `start` is the right
  end and `end` is the left end, so `text-anchor="end"` pushes the text out of its box. Use `middle` for
  labels, or check the result. Keep numbers and Latin labels in their own `<text>` elements, so the bidi
  algorithm does not reorder them.

## Figures: draw them with scripts

Diagrams are SVG files written by Python scripts, not drawn by hand and not screenshots, so a number, a
color or a label changes in one place and the figure follows.

- Put the script in `figure-scripts/` (or `scripts/` for a tool) and the SVG it writes in `media/`
  beside the document. A script locates its output from `__file__`, so it runs from any folder.
- Compute the numbers in the script. Do not type results that the script can calculate.
- After changing a script, run it and check `git status`: only the intended figures should change.
- Use SVG for diagrams and PNG only for screenshots of real output. Word cannot embed SVG, so
  `render.py` writes a PNG copy named `figure.svg.png` beside it; those copies are git-ignored.
- Text inside an SVG is set in the figure's own font stack. Name a Hebrew-capable font for Hebrew labels
  (`David`, `Gisha`, `Segoe UI` and `Arial` are on Windows).
- Do not rely on color alone to carry a meaning. Pair it with position, weight or a label.
- **Step by step.** For an animation, draw one frame per step with the same layout in every frame, so only
  the highlighted part moves. Put the frames in a stack, one image per paragraph, each a fragment that
  fades out when the next appears, the last one staying:

  ```markdown
  ::: {.r-stack}
  ![](media/step-1.svg){.fragment .fade-in-then-out}

  ![](media/step-2.svg){.fragment .fade-in-then-out}

  ![](media/step-3.svg){.fragment}
  :::
  ```

  A deck that sets `auto-stretch: false` and gives `.r-stack img` an explicit width keeps the frames the same size.

## Slides

- A deck is one `.md` file with a theme (`.scss`) beside it. The three folders in `examples/` show three
  different looks (light, dark, colorful) and left-to-right as well as right-to-left decks.
- Set `width: 1920`, `height: 1080` and `margin: 0` and design in pixels. Reveal scales the slide to the screen.
- `templates/click-next.html` makes a click anywhere on a slide advance one step, which is not
  reveal.js's default. Include it with `include-after-body: <path>/templates/click-next.html`
  (the path is relative to the deck).
- Math in slides is MathJax, and which version a deck gets depends on the Quarto version and the deck's
  `html-math-method`. Quarto 1.10's reveal.js output loaded MathJax 2.7.9 from a CDN (so formulas need
  internet access). If a formula shows as red error text, check which MathJax the page loads. For colored
  parts of a formula, write `\color{#hex}{body}` with braces around the body: that works in MathJax 2 and
  later, while `{\color{#hex} body}` and `\color[HTML]{...}` fail in MathJax 2.
- Put a formula next to a figure rather than inside the SVG when it should be selectable or typeset like the
  rest of the deck. To keep it in step with the figure, make figure and formula one fragment
  (`examples/matrix-multiplication/`).
- Speaker notes go in a `::: {.notes}` block.
- For movement between slides use `auto-animate="true"` on consecutive slides. Elements with the same
  `data-id` move and recolor smoothly (`examples/knesset/`).

## Checking your work

Look at what you made. After a render, open the deck, click through every step and check the figures and
the Hebrew. A deck that renders without an error can still be blank, clipped or in the wrong order.
