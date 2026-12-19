# Prompts

Requests to paste into Claude Code (or another assistant) to get slides and figures. Replace the parts in
`<angle brackets>`. They assume the assistant has read `AGENTS.md`, which this repository provides. In your
own project, copy `AGENTS.md` there too, or start with "Read <path to QuartoTools>/AGENTS.md first."

None of these is a rule. They are starting points, and the wording of your own taste (shorter slides, more
colour, a different order) is the part worth adding.

## Make a figure

> Draw a figure for <what it shows> as an SVG, written by a Python script in `figure-scripts/` that puts the
> file in `media/`. Compute the numbers in the script. Show <the idea in one picture>. Then render the deck and
> look at it, and tell me what is cramped, clipped or unclear.

## Make a step-by-step animation

> Show <the process> one step at a time. Make one SVG frame per step, with the same layout in every frame so only
> the highlighted part changes, from a script that writes all the frames. Put them in a stack of fragments on one
> slide, as `AGENTS.md` describes. The frames should show <what is highlighted in each step>.

## Make a deck

> Make a reveal.js deck on <topic> for <audience>, in <Hebrew / English>, of about <n> slides, as a `.md`
> file in `<folder>`. Use `examples/<closest example>/` as the model for structure and theme, but give it its
> own look: <colors or mood>. Draw every diagram with a script. Add click-to-advance. Render it, click through
> every slide, and fix what is wrong before you tell me it is done.

## Give a deck another look

> Take `<deck>.md` and make a copy of it with a different theme: <dark / light / colorful / quiet>. Keep the
> content and the figures; change only the `.scss`, and the figure colors if they no longer read well on the
> new background. Put it in a new folder so both versions stay.

## Convert a Word document

> Convert `<file>.docx` to Markdown with `scripts/docx_to_qmd.py`, naming the output `<file>.md` (the script's
> `-o` accepts any name), render it to
> Word and to HTML with `render.py`, and compare it with the original. List anything that came out
> different, especially tables, lists and Hebrew with numbers or English words in it.

## Fix what looks wrong

> Open `<deck>.html` and click through it. For each slide that has text running outside its box, a figure cut
> off, an empty lower half, or a number in the wrong place, say what is wrong. Then fix the source (the
> `.md`, the `.scss` or the figure script), not the HTML, render again and check again.
