# Lab 7

Code

Multiplication in the Natural Number Game

Published

Last modified: 2027-01-01 09:42:39 (PST)

CSCI 201, Winter 2027. Week 7 lab.

## Purpose

In this lab you prove the laws of multiplication by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) in the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4), a game played in the Lean [proof assistant](../../chapters/labs/lab5.llms.md#def-proof-assistant). You then write three of the [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) on paper and compare the paper proof that multiplication is commutative with its Lean version.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof): induction, in Lean and on paper.

## Before you start

### The big idea

In [Lab 5](../../chapters/labs/lab5.llms.md) you proved facts about addition in [Lean](https://lean-lang.org/) by playing the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4). Multiplication is defined by recursion on its second [input](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), just as addition is. In this lab you prove facts about multiplication in the game, then write the same [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) on paper, as proofs by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) in the style of the course notes.

### Submission

Submit two files on Canvas by the deadline:

- `nng-progress.json`, your game progress, downloaded from the game after you finish [Exercise 1](#exr-lab7-1);
- `lab7.pdf`, your typed answers to Exercises [2](#exr-lab7-2), [3](#exr-lab7-3), [4](#exr-lab7-4), and [5](#exr-lab7-5), made with any tool you like.

The game checks [Exercise 1](#exr-lab7-1) itself, so the PDF needs nothing for it.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

In this lab, your answers and code are your Lean [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) in the game and your written proofs in `lab7.pdf`.

At the top of `lab7.pdf`, please write “AI tools used:” followed by the name of each AI tool that you used anywhere in this lab, [Exercise 1](#exr-lab7-1) included, or “none”.

## Exercises

### Playing the game

Open the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4) in a web browser. Multiplication World opens once Addition World is finished, so start from your [Lab 5](../../chapters/labs/lab5.llms.md) progress: open the game’s menu (the three lines at the top right), choose **Upload**, and pick the `nng-progress.json` you saved in Lab 5. The game keeps your progress only in the browser you play in, so download it again from the same menu before you leave the lab, as in [Lab 5](../../chapters/labs/lab5.llms.md#saving-your-progress).

> **NOTE:**
>
> **Exercise 1** Solve all 9 levels of Multiplication World.

### Writing the proofs on paper

The game defines multiplication by two rules, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$:

$$a \times 0 = 0
\qquad \text{(M1)}$$

$$a \times{\operatorname{succ}\mathopen{}\left(b\right)\mathclose{}} = a \times b + a
\qquad \text{(M2)}$$

The game calls (M1) `mul_zero` and (M2) `mul_succ`. Since ${\operatorname{succ}\mathopen{}\left(b\right)\mathclose{}}$ is $b + 1$, rule (M2) says that $a$ times $b + 1$ is $a$ times $b$, plus one more $a$.

In Exercises [2](#exr-lab7-2), [3](#exr-lab7-3), and [4](#exr-lab7-4), prove the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), on paper, typed. You may use:

- (M1) and (M2);
- the addition rules (A1) $a + 0 = a$ and (A2) $a + {\operatorname{succ}\mathopen{}\left(b\right)\mathclose{}} = {\operatorname{succ}\mathopen{}\left(a + b\right)\mathclose{}}$ from [Lab 5](../../chapters/labs/lab5.llms.md#writing-the-proofs-on-paper);
- the facts you proved in Lab 5’s Exercises 3 to 5:
  - $0 + n = n$;
  - ${\operatorname{succ}\mathopen{}\left(a\right)\mathclose{}} + b = {\operatorname{succ}\mathopen{}\left(a + b\right)\mathclose{}}$;
  - $a + b = b + a$;
- the fact (R) $(a + b) + c = (a + c) + b$, which the game calls `add_right_comm` (Addition World, level 5);
- the [induction hypothesis](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) and the exercises before the one you are proving.

Each rule and fact holds for all its variables in ${\mathbb{Z}_{\geq 0}}$, so you may apply it with any [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in place of a variable, and to any part of an expression, such as a term inside ${\operatorname{succ}\mathopen{}\left(\ldots\right)\mathclose{}}$. Write each [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) in the shape you used in Lab 5: the statement $P$ and the variable you induct on, a [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) that proves $P(0)$, and an inductive step that supposes $P(k)$ and proves $P({\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}})$. Write each equation on its own line, and give the reason for each step in parentheses after it, such as (M2), (induction hypothesis), or ([Exercise 2](#exr-lab7-2)). Using a rule left to right replaces its left side by its right side, as written above. When you use a rule from right to left, say so, as in (M1, used right to left). You may prove an equation as one chain from its left side to its right side, or as two chains, one from each side, that reach the same expression. Replacing a term by one equal to it needs no other reason.

> **NOTE:**
>
> **Exercise 2** Prove that $0 \times n = 0$ for every $n$ in ${\mathbb{Z}_{\geq 0}}$.

> **NOTE:**
>
> **Exercise 3** Prove that ${\operatorname{succ}\mathopen{}\left(a\right)\mathclose{}} \times b = a \times b + b$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$, by fixing $a$ and using [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $b$.

> **NOTE:**
>
> **Exercise 4** Prove that $a \times b = b \times a$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$, by fixing $a$ and using [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $b$.

> **NOTE:**
>
> **Exercise 5** Set your Lean proof of `mul_comm` (Multiplication World, level 4) beside your paper proof in [Exercise 4](#exr-lab7-4). In the game, `rw` does not close a goal by itself: `rfl` closes it once both sides are the same.
>
> Name the line or part of the paper proof that does the same job as each tactic in the Lean proof and as each [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) named inside a `rw [...]`.

## Wrapping up

### Before you submit

Check that:

- the game shows all 9 levels of Multiplication World as solved;
- you downloaded `nng-progress.json` after finishing them;
- `lab7.pdf` has your name and your answers to Exercises [2](#exr-lab7-2), [3](#exr-lab7-3), [4](#exr-lab7-4), and [5](#exr-lab7-5);
- `lab7.pdf` starts with your “AI tools used:” line, naming each tool or “none” (a request: no points depend on it);
- each step of Exercises [2](#exr-lab7-2), [3](#exr-lab7-3), and [4](#exr-lab7-4) gives its reason.

### Resources

- [The Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4)
- [Lab 5](../../chapters/labs/lab5.llms.md), for the addition rules and the shape of a [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof)
- [Proof by induction, in the course notes](https://morrison-lab.github.io/mcs/chapters/induction.html#sec-induction)
- [Recursive definitions, in the course notes](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-recursive-definitions)
- [Proofs about recursive definitions, in the course notes](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-recursive-proofs)

Back to top
