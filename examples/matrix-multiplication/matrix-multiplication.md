---
title: "Multiplying Matrices"
subtitle: "A 3×4 matrix times a 4×2 matrix"
author: "A QuartoTools example deck"
# The project defaults (../../_quarto.yml) are Hebrew, right to left. This deck is English.
lang: en
dir: ltr
from: markdown
format:
  revealjs:
    theme: [default, paper.scss]
    width: 1920
    height: 1080
    margin: 0
    center: false
    auto-stretch: false
    controls: false
    progress: true
    slide-number: true
    hash: true
    transition: fade
    transition-speed: fast
    # Click anywhere on a slide to go to the next step.
    include-after-body: ../../templates/click-next.html
---

## Which matrices can be multiplied?

![](media/shapes-AB.svg)

- The **inner** numbers must match: <span class="a">4</span> = <span class="a">4</span>
- The **outer** numbers give the shape of the product: <span class="c">3×2</span>

## One cell at a time

::: {.r-stack}
![](media/matmul-step-11.svg){.fragment .fade-in-then-out}

![](media/matmul-step-12.svg){.fragment .fade-in-then-out}

![](media/matmul-step-21.svg){.fragment .fade-in-then-out}

![](media/matmul-step-22.svg){.fragment .fade-in-then-out}

![](media/matmul-step-31.svg){.fragment .fade-in-then-out}

![](media/matmul-step-32.svg){.fragment}
:::

::: {.notes}
Click to step through the six cells of C. Each frame highlights the row of A, the column of B
and the cell of C that they produce. The frames come from figure-scripts/make_matmul_svg.py.
:::

## The rule

$$c_{ij} \;=\; \sum_{k=1}^{4} a_{ik}\, b_{kj}$$

Each cell of <span class="c">C</span> is the sum of products of
a <span class="a">row of A</span> with a <span class="b">column of B</span>.

::: {.fragment}
Three rows, two columns, four products each: **3 · 2 · 4 = 24** multiplications.
:::

## The order matters

![](media/shapes-BA.svg)

- <span class="b">B</span> (4×2) times <span class="a">A</span> (3×4): the inner numbers are <span class="bad">2 and 3</span>
- Even when both orders exist, $AB \neq BA$ in general
