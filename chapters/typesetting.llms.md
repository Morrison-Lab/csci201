# Typesetting Your Homework

Code

How to type math, proofs and code for CSCI 201, with Quarto or the tool you already use

Published

Last modified: 2026-12-09 21:35:22 (PST)

The syllabus asks you to [type all written work](../chapters/syllabus.llms.md#homework-and-worksheets). This page shows you how. I recommend [Quarto](https://quarto.org/), but any tool that produces a readable PDF is fine, including LaTeX, a Jupyter notebook and the equation editor in Microsoft Word or Google Docs.

## Why type your homework

Typing takes longer than writing by hand at first. It pays off in a few ways:

- You can revise a proof without recopying it, so you are more likely to fix the step that bothers you.
- I can read every symbol, so my feedback is about your reasoning, not your handwriting.
- Typeset math is how computer scientists write papers and documentation, so the skill outlasts this course.

You can still work problems out on paper first, then type the clean version.

## What to submit

I suggest submitting one PDF per assignment on Canvas, with the problems in order and each one labeled with its number. You can draw diagrams by hand (see [Diagrams](#diagrams)). Put code in a fixed-width font, not in a screenshot.

## Quarto (recommended)

A Quarto document is a plain-text Markdown file (`.qmd`) in which you write math with LaTeX notation between dollar signs. Quarto renders it to PDF. I recommend it because:

- the source is mostly plain text, so there is little to learn before you can start;
- the math notation is the same LaTeX notation that every other tool on this page uses;
- it highlights Racket code in a fixed-width font;
- the course notes and this site are written in it, so you can see how anything is typed through the “View source” link on each page.

### Set it up

1.  Install Quarto from [quarto.org/docs/get-started](https://quarto.org/docs/get-started/).

2.  Install TinyTeX, a small LaTeX distribution that Quarto uses to make PDFs. Run this once in a terminal:

    ``` bash
    quarto install tinytex
    ```

3.  Pick an editor. [VS Code](https://code.visualstudio.com/) with the Quarto extension, [Positron](https://positron.posit.co/) and [RStudio](https://posit.co/download/rstudio-desktop/) all work. Each has a Render or Preview button. Any text editor also works. To make the PDF from a terminal, run `quarto render hw1.qmd`.

### A homework template

Save this as `hw1.qmd`. Change the title and name, then render it:

```` markdown
---
title: "CSCI 201 Homework 1"
author: "Your Name"
format: pdf
---

## Problem 1

Let $n$ be an integer.
We show that if $n$ is odd, then $n^2$ is odd.

*Proof.*
Suppose $n$ is odd.
Then $n = 2k + 1$ for some integer $k$, so
$$
n^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1.
$$
Since $2k^2 + 2k$ is an integer, $n^2$ is odd. $\blacksquare$

## Problem 2

```racket
(define (square x)
  (* x x))
```
````

A few things to notice:

- `$...$` puts math inside a sentence, and `$$...$$` puts it on its own line.
- `##` starts a heading. Use one per problem.
- A blank line starts a new paragraph. A single line break does not, so you can put each sentence on its own line, as I do, which makes a long proof easier to revise.
- Code goes between lines of three backticks, with the language name after the first.

Quarto’s own [Markdown basics](https://quarto.org/docs/authoring/markdown-basics.html) page covers lists, tables, bold and italics, and images.

## Other tools

Use whichever of these you already know. The math notation in [the cheat sheet below](#cheat-sheet) works in LaTeX, Quarto and Jupyter. Word and Google Docs accept most of it.

### LaTeX

If you already use LaTeX, keep using it. [Overleaf](https://www.overleaf.com/) runs LaTeX in a web browser, with nothing to install. Load the `amsmath`, `amssymb` and `amsthm` packages for the notation and the `proof` environment. Put code in a `verbatim` environment, or use the `listings` package.

### Jupyter notebooks

Markdown cells in a Jupyter notebook accept the same `$...$` and `$$...$$` math as Quarto. Put each problem in its own Markdown cell. Put code in code cells or fenced code blocks. To make a PDF, use File \> Save and Export Notebook As \> PDF (it needs a LaTeX installation), or export to HTML and print that to PDF from your browser. Quarto can also render a notebook directly: `quarto render hw1.ipynb --to pdf`.

### Microsoft Word or Google Docs

Both have an equation editor:

- **Word:** Insert \> Equation, or press Alt and = together. Recent versions accept most LaTeX commands, such as `\forall` and `\in`, typed into the equation box.
- **Google Docs:** Insert \> Equation. Typing a command such as `\forall` followed by a space inserts the symbol.

Both editors know fewer commands than LaTeX does. If a command from the cheat sheet does nothing, look for the symbol in the editor’s symbol menu. Put code in a fixed-width font, such as Consolas or Courier New. Before you submit, export to PDF (File \> Save As or File \> Download).

## Math cheat sheet

Each row shows what to type between dollar signs and what you get.

### Logic

| You type                         | You get                          |
|----------------------------------|----------------------------------|
| `\neg p`                         | $\neg p$                         |
| `p \land q`, `p \lor q`          | $p \land q$, $p \lor q$          |
| `p \to q`, `p \leftrightarrow q` | $p \to q$, $p \leftrightarrow q$ |
| `p \implies q`, `p \iff q`       | $p \implies q$, $p \iff q$       |
| `p \equiv q`                     | $p \equiv q$                     |
| `\forall x \in S,\ P(x)`         | $\forall x \in S,\ P(x)$         |
| `\exists x \in S,\ P(x)`         | $\exists x \in S,\ P(x)$         |
| `\top`, `\bot`                   | $\top$, $\bot$                   |

### Sets

| You type | You get |
|----|----|
| `\{1, 2, 3\}` | $\{1, 2, 3\}$ |
| `\{x \in \mathbb{Z} \mid x > 0\}` | $\{x \in \mathbb{Z} \mid x > 0\}$ |
| `x \in A`, `x \notin A` | $x \in A$, $x \notin A$ |
| `A \subseteq B`, `A \subset B` | $A \subseteq B$, $A \subset B$ |
| `A \cup B`, `A \cap B`, `A \setminus B` | $A \cup B$, $A \cap B$, $A \setminus B$ |
| `\overline{A}`, `\emptyset` | $\overline{A}$, $\emptyset$ |
| `A \times B`, `\mathcal{P}(A)`, `\lvert A \rvert` | $A \times B$, $\mathcal{P}(A)$, $\lvert A \rvert$ |
| `\mathbb{N}`, `\mathbb{Z}`, `\mathbb{Q}`, `\mathbb{R}` | $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$ |

Plain `{` and `}` are invisible in LaTeX math, so [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) braces need the backslash: `\{` and `\}`.

### Numbers and functions

| You type | You get |
|----|----|
| `x^2`, `x^{n+1}`, `a_i`, `a_{i+1}` | $x^2$, $x^{n+1}$, $a_i$, $a_{i+1}$ |
| `\frac{a}{b}`, `\sqrt{n}` | $\frac{a}{b}$, $\sqrt{n}$ |
| `a \le b`, `a \ge b`, `a \ne b` | $a \le b$, $a \ge b$, $a \ne b$ |
| `a \mid b`, `a \equiv b \pmod{n}` | $a \mid b$, $a \equiv b \pmod{n}$ |
| `\lfloor x \rfloor`, `\lceil x \rceil` | $\lfloor x \rfloor$, $\lceil x \rceil$ |
| `\sum_{i=1}^{n} i`, `\prod_{i=1}^{n} i` | $\sum_{i=1}^{n} i$, $\prod_{i=1}^{n} i$ |
| `f \colon A \to B`, `g \circ f` | $f \colon A \to B$, $g \circ f$ |
| `O(n \log n)`, `\Theta(n^2)` | $O(n \log n)$, $\Theta(n^2)$ |
| `\binom{n}{k}`, `n!` | $\binom{n}{k}$, $n!$ |
| `1, 2, \ldots, n` | $1, 2, \ldots, n$ |
| `\text{if } n \text{ is even}` | $\text{if } n \text{ is even}$ |

### Chains of equations

Line up a calculation on its equals signs with `aligned`, ending each line but the last with `\\` and putting `&` just before each sign:

``` markdown
$$
\begin{aligned}
\sum_{i=1}^{k+1} i &= \sum_{i=1}^{k} i + (k + 1) \\
  &= \frac{k(k+1)}{2} + (k + 1) \\
  &= \frac{(k+1)(k+2)}{2}.
\end{aligned}
$$
```

$$\begin{aligned}
\sum_{i=1}^{k+1} i &= \sum_{i=1}^{k} i + (k + 1) \\
  &= \frac{k(k+1)}{2} + (k + 1) \\
  &= \frac{(k+1)(k+2)}{2}.
\end{aligned}$$

### Truth tables

In Quarto, Jupyter and other Markdown, write a [truth table](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-truth-table) as a Markdown table:

``` markdown
| $p$ | $q$ | $p \to q$ |
|:---:|:---:|:---------:|
|  T  |  T  |     T     |
|  T  |  F  |     F     |
|  F  |  T  |     T     |
|  F  |  F  |     T     |
```

| $p$ | $q$ | $p \to q$ |
|:---:|:---:|:---------:|
|  T  |  T  |     T     |
|  T  |  F  |     F     |
|  F  |  T  |     T     |
|  F  |  F  |     T     |

### Finding a symbol

If a symbol is not here, draw it in [Detexify](https://detexify.kirelabs.org/classify.html), which tells you the LaTeX command for it.

## Diagrams

[Graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges), [trees](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) and automata are often quicker to draw by hand. Draw them neatly on paper or a tablet. Take a photo or scan, then put the image in your document:

``` markdown
![The graph for Problem 3.](problem-3.jpg)
```

In Word or Google Docs, use Insert \> Image.

## Common problems

- **Text runs together in math.** Math mode ignores spaces and sets letters in italics. Wrap words in `\text{...}`. Add a space with `\` or `\quad`.
- **A superscript or subscript covers only one character.** `x^n+1` gives $x^n+1$. Use braces for more: `x^{n+1}` gives $x^{n+1}$.
- **The render fails with a LaTeX error.** Look for a `$` without its partner, or a `{` without its `}`. Comment out half the document to find the line that breaks it.
- **A symbol pasted from a web page does not render in the PDF.** Type the LaTeX command instead of pasting the Unicode character.

## If typing is a barrier

The [syllabus](../chapters/syllabus.llms.md#homework-and-worksheets) says what to do if a disability makes typing hard or your tools break before a deadline. Typing applies to homework and worksheets. You write exams by hand, in class.

## Acknowledgments

This page was inspired by the [Guide to LaTeX](https://web.stanford.edu/class/archive/cs/cs103/cs103.1272/guide_to_latex) from Stanford’s CS103, *Mathematical Foundations of Computing*.

Back to top
