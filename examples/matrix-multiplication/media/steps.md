::: {.step .fragment .fade-in-then-out}
![](media/matmul-step-11.svg)

$$c_{11} = \color{#C2600A}{1} \cdot \color{#1F63C6}{2} + \color{#C2600A}{2} \cdot \color{#1F63C6}{0} + \color{#C2600A}{0} \cdot \color{#1F63C6}{1} + \color{#C2600A}{1} \cdot \color{#1F63C6}{4} = \color{#228B4E}{\mathbf{6}}$$

[row 1 of A]{.a} times [column 1 of B]{.b}
:::

::: {.step .fragment .fade-in-then-out}
![](media/matmul-step-12.svg)

$$c_{12} = \color{#C2600A}{1} \cdot \color{#1F63C6}{1} + \color{#C2600A}{2} \cdot \color{#1F63C6}{3} + \color{#C2600A}{0} \cdot \color{#1F63C6}{0} + \color{#C2600A}{1} \cdot \color{#1F63C6}{2} = \color{#228B4E}{\mathbf{9}}$$

[row 1 of A]{.a} times [column 2 of B]{.b}
:::

::: {.step .fragment .fade-in-then-out}
![](media/matmul-step-21.svg)

$$c_{21} = \color{#C2600A}{3} \cdot \color{#1F63C6}{2} + \color{#C2600A}{1} \cdot \color{#1F63C6}{0} + \color{#C2600A}{2} \cdot \color{#1F63C6}{1} + \color{#C2600A}{0} \cdot \color{#1F63C6}{4} = \color{#228B4E}{\mathbf{8}}$$

[row 2 of A]{.a} times [column 1 of B]{.b}
:::

::: {.step .fragment .fade-in-then-out}
![](media/matmul-step-22.svg)

$$c_{22} = \color{#C2600A}{3} \cdot \color{#1F63C6}{1} + \color{#C2600A}{1} \cdot \color{#1F63C6}{3} + \color{#C2600A}{2} \cdot \color{#1F63C6}{0} + \color{#C2600A}{0} \cdot \color{#1F63C6}{2} = \color{#228B4E}{\mathbf{6}}$$

[row 2 of A]{.a} times [column 2 of B]{.b}
:::

::: {.step .fragment .fade-in-then-out}
![](media/matmul-step-31.svg)

$$c_{31} = \color{#C2600A}{0} \cdot \color{#1F63C6}{2} + \color{#C2600A}{4} \cdot \color{#1F63C6}{0} + \color{#C2600A}{1} \cdot \color{#1F63C6}{1} + \color{#C2600A}{2} \cdot \color{#1F63C6}{4} = \color{#228B4E}{\mathbf{9}}$$

[row 3 of A]{.a} times [column 1 of B]{.b}
:::

::: {.step .fragment}
![](media/matmul-step-32.svg)

$$c_{32} = \color{#C2600A}{0} \cdot \color{#1F63C6}{1} + \color{#C2600A}{4} \cdot \color{#1F63C6}{3} + \color{#C2600A}{1} \cdot \color{#1F63C6}{0} + \color{#C2600A}{2} \cdot \color{#1F63C6}{2} = \color{#228B4E}{\mathbf{16}}$$

[row 3 of A]{.a} times [column 2 of B]{.b}
:::
