---
pagetitle: "שיפוע של פונקציה"
lang: he-IL
dir: rtl
format:
  revealjs:
    theme: [default, chalkboard.scss]
    rtl: true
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

## שיפוע של פונקציה {.cover}

מקו ישר לעקומה: שיפוע בנקודה אחת

## שיפוע של ישר

::: {.columns}
::: {.column width="55%"}
![](media/line-slope.svg){width="900px"}
:::
::: {.column width="45%"}
מתקדמים <span class="y">Δx</span> ימינה, עולים <span class="y">Δy</span>.

$$m = \frac{\Delta y}{\Delta x} = \frac{2}{4} = \frac{1}{2}$$

בישר, השיפוע זהה בכל מקום.
:::
:::

## ומה בעקומה?

::: {.r-stack}
![](media/secant-0.svg){.fragment .fade-in-then-out}

![](media/secant-1.svg){.fragment .fade-in-then-out}

![](media/secant-2.svg){.fragment .fade-in-then-out}

![](media/secant-3.svg){.fragment .fade-in-then-out}

![](media/secant-4.svg){.fragment .fade-in-then-out}

![](media/secant-5.svg){.fragment}
:::

::: {.notes}
לוחצים כדי להקטין את h. החותך P–Q מסתובב, והשיפוע שלו מתקרב ל-2.
התמונות נוצרות על ידי figure-scripts/make_slope_svg.py.
:::

## ההגדרה

$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

השיפוע בנקודה הוא הגבול של שיפועי החותכים.

## דוגמה: $f(x) = x^2$

$$\begin{aligned}
\frac{f(x+h) - f(x)}{h} &= \frac{(x+h)^2 - x^2}{h} \\[4pt]
&= \frac{2xh + h^2}{h} \;=\; 2x + h
\end{aligned}$$

::: {.fragment}
כש-$h \to 0$ מקבלים <span class="y">$f'(x) = 2x$</span>, ובנקודה $x=1$: השיפוע הוא <span class="y">2</span>.
:::
