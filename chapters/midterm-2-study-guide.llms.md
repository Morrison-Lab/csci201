# Midterm 2 Study Guide

Code

What to be able to do, what to reread and what to practice

Published

Last modified: 2026-12-25 12:44:35 (PST)

Check these skills before Midterm 2 on Wednesday, February 17. You will have the [note sheet](../chapters/note-sheets/midterm-2.llms.md) during the exam. It gives many of the definitions and [formulas](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression), but not all of them: it leaves out the [order of the common growth rates](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#thm-growth-chain), for example.

1.  Try each row’s exercise on paper before you open its solution. Some rows have an example or a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) instead. For those rows, read only the first lines, which say what to find or prove. Then write your own answer before you read the rest.
2.  If you get stuck, reread the part of the notes that the skill links to.
3.  When you can do the rows, take [Practice Midterm 2](../chapters/practice-exams/midterm-2.llms.md) in 50 minutes.
4.  Come back to the rows that match the exercises you missed.

This guide is not a list of the exam’s questions.

# Loop invariants

| Can you… | Practice |
|:---|:---|
| run a loop by hand, and write down its variables at each test of the [guard](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-guard)? | [Tracing a square-root loop](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exr-root-trace) exercise |
| list the passes of a [nested loop](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#sec-nested-loops) in order? | [Looking for a repeated entry](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exr-repeat-trace) exercise |
| show that one pass through the body keeps a [loop invariant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant) true? | [One pass through the body](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exr-root-step) exercise |
| show that a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is a loop invariant, at the first test and after each pass? | [The two ends of a reversal](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exr-reverse-sum) exercise |
| explain why a loop stops, with a [loop variant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-variant)? | [A loop that halves](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exr-halving-stops) exercise |
| prove that an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) is [correct](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-correct-algorithm), with [initialization, maintenance and termination](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#rem-invariant-parts) steps? | [The square-root loop is correct](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exm-root-correct) example, after [what the loop promises](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exm-root-spec) |
| choose a loop invariant that is [strong enough](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#sec-strong-invariants) to prove what the loop promises? | [The reversal is correct](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#exm-reverse-correct) example |

Table 1: [Loop invariant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant) skills.

# Strong induction

| Can you… | Practice |
|:---|:---|
| check the first few cases of a claim by hand? | [Breaking a chocolate bar](https://morrison-lab.github.io/mcs/chapters/induction.html#exr-chocolate-small) exercise |
| write a [proof by strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction), with every [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) that its step needs? | [Fibonacci numbers and powers of 2](https://morrison-lab.github.io/mcs/chapters/induction.html#exm-strong-induction) example |

Table 2: [Strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) skills.

# Recursion

| Can you… | Practice |
|:---|:---|
| find the first terms of a [recursively defined sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-recursive-sequence)? | [Double and subtract one](https://morrison-lab.github.io/mcs/chapters/recursion.html#exr-doubling-terms) exercise |
| find the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of a [recursively defined set](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-set)? | [Building a set of integers](https://morrison-lab.github.io/mcs/chapters/recursion.html#exr-odd-set) exercise |
| run a [recursive function in Racket](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-racket-recursion) by hand? | [Tracing a recursive Racket function](https://morrison-lab.github.io/mcs/chapters/recursion.html#exr-binary-trace) exercise |
| write down each call that a [recursive algorithm](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-algorithm) makes, and what it returns? | [Is it a palindrome?](https://morrison-lab.github.io/mcs/chapters/recursion.html#exr-palindrome-trace) exercise |
| build a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation")? | [Building a list with `cons`](https://morrison-lab.github.io/mcs/chapters/recursion.html#exr-cons-list) exercise |
| put the lines of a [recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion) on a list in order? | [Ordering a recursion on a list](https://morrison-lab.github.io/ifp/chapters/lists.html#exr-count-evens-parsons) exercise |
| write a [recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion) on a number? | [Building a string of stars](https://morrison-lab.github.io/ifp/chapters/recursive-functions.html#exr-stars) exercise |
| write a [recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion) on a list? | [Finding the element at a position](https://morrison-lab.github.io/ifp/chapters/lists.html#exr-list-ref) exercise |
| find a [greatest common divisor](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-gcd) with [Euclid’s algorithm](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-euclids-algorithm)? | [The greatest common divisor of 252 and 198](https://morrison-lab.github.io/mcs/chapters/recursion.html#exr-euclid-trace) exercise |

Table 3: [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html) skills.

For each recursive function, also check which [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) reach its [base case](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-definition). A call that never reaches one does not stop.

# Recurrence relations

| Can you… | Practice |
|:---|:---|
| find the first terms of a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) from its [recurrence relation](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-recurrence-relation)? | [Double and add a power of 2](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-double-plus-power-terms) exercise |
| substitute a recurrence relation into itself, which is the first part of [iteration](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-iteration)? | [Using the recurrence relation three times](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-substitute-once) exercise |
| find a [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) by [iteration](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-iteration)? | [Unrolling a recurrence relation](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exm-double-plus-power-iteration) example |
| check a [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) against the first few terms? | [Checking a guess](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-triple-plus-power-check) exercise |
| [prove a closed form by induction](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#sec-closed-form-induction)? | [A closed form and its proof](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#thm-triple-plus-power-closed) [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) |
| count the calls that a [recursive algorithm](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-algorithm) makes? | [How many calls does `pal` make?](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-pal-calls) exercise |
| write a recurrence relation for the number of calls? | [The running time of `pal`](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exm-pal-running-time) example |
| write down every call when a function [calls itself twice](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#sec-two-calls)? | [A function that calls itself twice](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-twice-calls) exercise |
| write a recurrence relation for the [running time](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-running-time) of an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that [splits its input](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-divide-and-conquer)? | [The same check on a cube](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-scan-recurrence) exercise |

Table 4: [Recurrence relation](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-recurrence-relation) skills.

# Growth rates

| Can you… | Practice |
|:---|:---|
| say which of two [running times](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-running-time) is smaller on large [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument)? | [Which running time is better?](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#exr-linear-quadratic) exercise |
| put the [common growth rates](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#thm-growth-chain) in order? | [Ordering growth rates at four](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#exr-growth-order-four) exercise |
| find [witnesses](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-witness) for a [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o) bound? | [One constant for every term of a quadratic](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#exr-quadratic-witness) exercise and [combining two bounds](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#exr-combine-bounds) exercise |
| prove that a big-O bound is [false](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#sec-disproving-bounds)? | [A bound to disprove](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#exr-not-big-o) exercise |
| show a [big-Theta](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-theta) bound from a big-O bound and a [big-Omega](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-omega) bound? | [A cubic from above](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#exm-cubic-big-o) example and [the same cubic from below](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#exm-cubic-big-omega) example |
| count how many times the body of a nested loop runs? | [Printing a multiplication table](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#exr-table-loops) exercise |

Table 5: [Growth rate](https://morrison-lab.github.io/mcs/chapters/growth-rates.html) skills.

# Skills from Midterm 1

A proof about a loop or a [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) uses [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction). If the maintenance step of a loop proof is hard, or the inductive step for a closed form, go back to the induction rows of the [Midterm 1 Study Guide](../chapters/midterm-1-study-guide.llms.md#tbl-sg1-induction).

Back to top
