# Lean Lab

Code

Induction in the Natural Number Game

Published

Last modified: 2026-12-11 01:17:19 (PST)

CSCI 201, Winter 2027. Week 4 lab.

## The big idea

A proof assistant is a program that checks every step of a proof. In this lab you prove facts about addition in [Lean](https://lean-lang.org/), a proof assistant, by playing the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4). Then you write the same [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) on paper, as proofs by induction in the style of the course notes.

## What you submit

Submit two files on Canvas by the deadline:

- `nng-progress.json`, your game progress, downloaded from the game (see [Saving your progress](#saving-your-progress));
- `lean-lab.pdf`, your typed answers to Tasks 3 to 6, typed in any editor or word processor you like.

The game checks Tasks 1 and 2 itself, so the PDF needs no answers for them.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

In this lab, your answers and code are your Lean [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) in the game and your written proofs in `lean-lab.pdf`.

At the top of `lean-lab.pdf`, please write “AI tools used:” followed by the name of each AI tool that you used anywhere in this lab, Tasks 1 and 2 included, or “none”.

## Playing the game

Open the [Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4) in a web browser. There is nothing to install. Read each level’s introduction before you start it: the game teaches each new tactic there.

### Saving your progress

The game saves your progress only in the browser you play in. It keeps nothing on a server, so clearing the browser’s history or site data erases it, and a lab computer may clear it when you log out.

- Before you leave the lab, open the game’s menu (the three lines at the top right), choose **Download**, and keep the file. Download it again after you finish the last level, and rename that file `nng-progress.json` to submit it.
- To continue on another computer, open the same menu, choose **Upload**, and pick that file. Uploading replaces whatever progress that browser already has.

### Notation

The game writes `ℕ` for the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${\mathopen{}\left\{0, 1, 2, \ldots\right\}\mathclose{}}$. The course notes [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) that set by ${\mathbb{Z}_{\geq 0}}$, since some books leave 0 out of the [natural numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-natural-numbers). The game’s `ℕ` includes 0, so it is exactly ${\mathbb{Z}_{\geq 0}}$.

The game builds ${\mathbb{Z}_{\geq 0}}$ from `0` and a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `succ`, the **successor**, where `succ n` stands for $n + 1$: every element of ${\mathbb{Z}_{\geq 0}}$ is either 0 or ${\operatorname{succ}\mathopen{}\left(n\right)\mathclose{}}$ for some $n$ in ${\mathbb{Z}_{\geq 0}}$. This is the recursive description of ${\mathbb{Z}_{\geq 0}}$ in the course notes’ chapter on recursion.

### Task 1

Finish all 8 levels of Tutorial World.

### Task 2

Finish all 5 levels of Addition World.

## Writing the proofs on paper

The game defines addition by two rules, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$:

$$a + 0 = a
\qquad \text{(A1)}$$

$$a + {\operatorname{succ}\mathopen{}\left(b\right)\mathclose{}} = {\operatorname{succ}\mathopen{}\left(a + b\right)\mathclose{}}
\qquad \text{(A2)}$$

The game calls (A1) `add_zero` and (A2) `add_succ`.

In Tasks 3 to 5, prove the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) by induction, on paper, typed. Use only (A1), (A2), the [induction hypothesis](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) and the tasks before the one you are proving. (A1) and (A2) hold for all $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$, so you may apply them with any [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in place of $a$ or $b$, such as ${\operatorname{succ}\mathopen{}\left(a\right)\mathclose{}}$ or 0. Write the proof in the shape the course notes give for a [proof by induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction):

- the statement $P$ you prove, and the variable you induct on;
- a [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), which proves $P(0)$;
- an inductive step, which supposes $P(k)$ and proves $P({\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}})$.

Since ${\operatorname{succ}\mathopen{}\left(k\right)\mathclose{}} = k + 1$, this is ordinary induction starting at 0. Write each equation on its own line, and give the reason for each step in parentheses after it, such as (A2), (induction hypothesis) or (Task 3). When you use a rule from right to left, say so, as in (A1, used right to left). Replacing a term by one equal to it needs no other reason.

### Task 3

Prove that $0 + n = n$ for every $n$ in ${\mathbb{Z}_{\geq 0}}$.

### Task 4

Prove that ${\operatorname{succ}\mathopen{}\left(a\right)\mathclose{}} + b = {\operatorname{succ}\mathopen{}\left(a + b\right)\mathclose{}}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$. Fix $a$, and use induction on $b$.

### Task 5

Prove that $a + b = b + a$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a$ and $b$ in ${\mathbb{Z}_{\geq 0}}$. Fix $a$, and use induction on $b$.

### Task 6

Compare your Lean proof of `add_comm` (Addition World, level 3) with your paper proof in Task 5. For each tactic in the Lean proof, and for each [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) named inside a `rw [...]`, name the line or part of the paper proof that does the same job.

## Before you submit

Check that:

- the game shows all 8 levels of Tutorial World and all 5 levels of Addition World as solved;
- you downloaded `nng-progress.json` after finishing them;
- `lean-lab.pdf` has your name and your answers to Tasks 3 to 6;
- `lean-lab.pdf` starts with your “AI tools used:” line, naming each tool or “none” (a request: no points depend on it);
- each step of Tasks 3 to 5 gives its reason.

## Resources

- [The Natural Number Game](https://adam.math.hhu.de/g/leanprover-community/nng4)
- [Proof by induction, in the course notes](https://morrison-lab.github.io/mcs/chapters/induction.html#sec-induction)
- [Recursively defined sets, in the course notes](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-recursive-sets)

Back to top
