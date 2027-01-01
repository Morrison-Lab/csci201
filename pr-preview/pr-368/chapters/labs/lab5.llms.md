# Lab 5

Code

Induction in the Natural Number Game

Published

Last modified: 2027-01-01 09:39:24 (PST)

CSCI 201, Winter 2027. Week 5 lab.

## Purpose

In this lab you prove laws of addition, such as $0 + n = n$ and $a + b = b + a$, by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) in the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4). In that game you type each step in [Lean](https://lean-lang.org/). You then write a few of the same [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) on paper and compare one of them with its Lean version.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof): induction.

## Before you start

### The big idea

> **NOTE:**
>
> **Definition 1 (Proof assistant)** A **[proof assistant](https://en.wikipedia.org/wiki/Proof_assistant)** is a [program](https://morrison-lab.github.io/ifp/chapters/functional-programming.html#def-program) that checks every step of a [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof).

> **NOTE:**
>
> **Example 1 (Proof assistant)** [Lean](https://lean-lang.org/) is a [proof assistant](#def-proof-assistant). When a step of a [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) does not follow from the earlier steps, Lean rejects that step, and it marks the proof as unfinished until nothing is left to prove.

In this lab you prove facts about addition in [Lean](https://lean-lang.org/), a [proof assistant](#def-proof-assistant), by playing the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4). Then you write the same [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) on paper, as proofs by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) in the style of the course notes.

### Submission

Submit two files on Canvas by the deadline:

- `nng-progress.json`, your game progress, downloaded from the game (see [Saving your progress](#saving-your-progress));
- `lab5.pdf`, your typed answers to Exercises [3](#exr-lab5-3), [4](#exr-lab5-4), [5](#exr-lab5-5), and [6](#exr-lab5-6), made with any tool you like.

The game checks Exercises [1](#exr-lab5-1) and [2](#exr-lab5-2) itself, so the PDF needs nothing for them.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

In this lab, your answers and code are your Lean [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) in the game and your written proofs in `lab5.pdf`.

At the top of `lab5.pdf`, write your name. Under it, please write “AI tools used:” followed by the name of each AI tool that you used anywhere in this lab (Exercises [1](#exr-lab5-1) and [2](#exr-lab5-2) included). If you used none, write “AI tools used: none”.

## Exercises

### Playing the game

Open the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4) in a web browser. There is nothing to install. Read each level’s introduction before you start it: the game teaches each new tactic there.

#### Saving your progress

The game saves your progress only in the browser you play in. It keeps nothing on a server, so clearing the browser’s history or site data erases it, and a lab computer may clear it when you log out.

- Before you leave the lab, open the game’s menu (the three lines at the top right), choose **Download**, and keep the file. Download it again after you finish the last level, and rename that file `nng-progress.json` to submit it.
- To continue on another computer, open the same menu, choose **Upload**, and pick that file. Uploading replaces whatever progress that browser already has.

#### Notation

The game writes `ℕ` for the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${\mathopen{}\left\{0, 1, 2, \ldots\right\}\mathclose{}}$. The course notes [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) that set by ${\mathbb{Z}_{\geq 0}}$, since some books leave 0 out of the [natural numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-natural-numbers). The game’s `ℕ` includes 0, so it is exactly ${\mathbb{Z}_{\geq 0}}$.

The game builds ${\mathbb{Z}_{\geq 0}}$ from `0` and one [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), the [successor](#def-successor).

> **NOTE:**
>
> **Definition 2 (Successor)** The **successor** [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\operatorname{succ}$ [maps](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) each $n$ in ${\mathbb{Z}_{\geq 0}}$ to the next one, ${\operatorname{succ}\mathopen{}\left(n\right)\mathclose{}}$. The game writes ${\operatorname{succ}\mathopen{}\left(n\right)\mathclose{}}$ as `succ n`.

> **NOTE:**
>
> **Example 2 (Successor)** ${\operatorname{succ}\mathopen{}\left(0\right)\mathclose{}} = 1$ and ${\operatorname{succ}\mathopen{}\left(4\right)\mathclose{}} = 5$. Applying the [successor](#def-successor) twice to 0 gives ${\operatorname{succ}\mathopen{}\left({\operatorname{succ}\mathopen{}\left(0\right)\mathclose{}}\right)\mathclose{}} = 2$.

Every [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of ${\mathbb{Z}_{\geq 0}}$ is either 0 or ${\operatorname{succ}\mathopen{}\left(n\right)\mathclose{}}$ for some $n$ in ${\mathbb{Z}_{\geq 0}}$. This is the recursive description of ${\mathbb{Z}_{\geq 0}}$ in the course notes’ chapter on recursion.

> **NOTE:**
>
> **Exercise 1** Solve all 8 levels of Tutorial World.

> **NOTE:**
>
> **Exercise 2** Solve all 5 levels of Addition World.

### Writing the proofs on paper

The game defines addition by two rules, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$:

$$a + 0 = a
\qquad \text{(A1)}$$

$$a + {\operatorname{succ}\mathopen{}\left(b\right)\mathclose{}} = {\operatorname{succ}\mathopen{}\left(a + b\right)\mathclose{}}
\qquad \text{(A2)}$$

The game calls (A1) `add_zero` and (A2) `add_succ`.

In Exercises [3](#exr-lab5-3), [4](#exr-lab5-4), and [5](#exr-lab5-5), prove the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), on paper, typed. Use only (A1), (A2), the [induction hypothesis](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), and the paper exercises before the one you are proving. You may also use $1 = {\operatorname{succ}\mathopen{}\left(0\right)\mathclose{}}$, since the game defines 1 that way. Do not cite a level of the game: Addition World proves these same statements in Lean, so citing it would prove each one by itself. (A1) and (A2) hold for all $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$, so you may apply them with any [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in place of $a$ or $b$, such as ${\operatorname{succ}\mathopen{}\left(a\right)\mathclose{}}$ or 0. Write the proof in the shape the course notes give for a [proof by induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction):

- the statement $P$ you prove, and the variable you induct on;
- a [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), which proves $P(0)$;
- an inductive step, which supposes $P(k)$ and proves $P({\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}})$.

Ordinary [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) starting at 0 proves $P(k + 1)$ in its inductive step. The statement $P(k + 1)$ is the same as $P({\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}})$, because $k + 1$ and ${\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}}$ are equal:

$$\begin{aligned}
k + 1 &= k + {\operatorname{succ}\mathopen{}\left(0\right)\mathclose{}} && \text{(since } 1 = {\operatorname{succ}\mathopen{}\left(0\right)\mathclose{}}\text{)} \\
&= {\operatorname{succ}\mathopen{}\left(k + 0\right)\mathclose{}} && \text{(A2)} \\
&= {\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}} && \text{(A1)}
\end{aligned}
\tag{1}$$

So this is ordinary induction starting at 0. Write each equation on its own line, and give the reason for each step in parentheses after it, such as (A2), (induction hypothesis), or ([Exercise 3](#exr-lab5-3)). When you use a rule from right to left, say so, as in (A1, used right to left). Replacing a term by one equal to it needs no other reason.

> **NOTE:**
>
> **Exercise 3** Prove that $0 + n = n$ for every $n$ in ${\mathbb{Z}_{\geq 0}}$.

> **NOTE:**
>
> **Exercise 4** Prove that ${\operatorname{succ}\mathopen{}\left(a\right)\mathclose{}} + b = {\operatorname{succ}\mathopen{}\left(a + b\right)\mathclose{}}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$, by fixing $a$ and using [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $b$.

> **NOTE:**
>
> **Exercise 5** Prove that $a + b = b + a$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$, by fixing $a$ and using [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $b$.

> **NOTE:**
>
> **Exercise 6** This exercise compares your Lean proof of `add_comm` from level 3 of Addition World with your paper proof in [Exercise 5](#exr-lab5-5). Your answer in `lab5.pdf` starts with a copy of that Lean [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof), pasted from the game, so that the grader sees both [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) side by side. To copy it, open that proof in the game, click the terminal icon above the proof, and choose **Raw code**: the proof then shows as text that you can select and copy.
>
> Every name inside a `rw [...]` counts as a separate item, whether it names a rule of the game, such as `add_zero`, or the [induction hypothesis](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), such as `hd`. A tactic such as `rfl` closes a goal whose two sides are now the same, so match it to the line that ends that case.
>
> Name the line or part of the paper proof that does the same job as each tactic in the Lean proof and as each name inside a `rw [...]`.

## Wrapping up

### Before you submit

Check that:

- the game shows all 8 levels of Tutorial World and all 5 levels of Addition World as solved;
- you downloaded `nng-progress.json` after finishing them;
- `lab5.pdf` has your answers to Exercises [3](#exr-lab5-3), [4](#exr-lab5-4), [5](#exr-lab5-5), and [6](#exr-lab5-6), with your Lean [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of `add_comm` pasted at the start of your answer to [Exercise 6](#exr-lab5-6);
- `lab5.pdf` starts with your name and then your “AI tools used:” line, naming each tool or “none” (a request: no points depend on it);
- each step of Exercises [3](#exr-lab5-3), [4](#exr-lab5-4), and [5](#exr-lab5-5) gives its reason.

### Resources

- [The Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4)
- [Proof by induction, in the course notes](https://morrison-lab.github.io/mcs/chapters/induction.html#sec-induction)
- [Recursively defined sets, in the course notes](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-recursive-sets)

Back to top
