# Lab 2

Code

Approximating pi with recursion

Published

Last modified: 2026-12-20 01:05:28 (PST)

CSCI 201, Winter 2027. Week 2 lab.

## Purpose

In this lab you write a recursive Racket [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that adds up the terms of a series for pi. You then find how many terms the sum needs as the tolerance shrinks, and see how Racket prints exact and inexact numbers.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): a recursive Racket function.

## Before you start

### The big idea

A [loop](https://en.wikipedia.org/wiki/Control_flow#Loops) that adds up terms until they are small enough can be written as a recursive [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), whose [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) carry everything the loop would have kept in variables.

### What you submit

Submit one file, `lab2.rkt`, on Canvas by the deadline. Start from [`lab2.rkt`](lab2/lab2.rkt), and write your answers that are not code as comments under its label for each exercise, such as `;; Exercise 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what the function takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab2-test.rkt`](lab2/lab2-test.rkt), put it in the same folder as your `lab2.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file. Run the tests as often as you like while you work. Save the checklist under “Before you submit” for the end.

## Exercises

### The series

The number $\pi$ is the sum of this series: $$\pi = 4 - \frac{4}{3} + \frac{4}{5} - \frac{4}{7} + \frac{4}{9} - \cdots$$ Each term has numerator $4$ or $-4$, alternating in sign, and the denominators are the [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd) numbers $1, 3, 5, 7, \dots$. Adding up more terms gets closer to $\pi$, but slowly.

To add up the terms, keep track of three numbers: the numerator of the next term, its denominator, and the sum of the terms before it. At the start, the next term is $4/1$ and nothing has been added yet:

| Numerator | Denominator | Sum of the terms before |
|----------:|------------:|------------------------:|
|       4.0 |         1.0 |                     0.0 |
|      -4.0 |         3.0 |                     4.0 |
|       4.0 |         5.0 |                   2.667 |

> **NOTE:**
>
> **Exercise 1** Give the next three rows of the table in comments, with each sum to three decimal places.

> **NOTE:**
>
> **Exercise 2** Explain in words, in comments, how each row of the table is made from the row before it.

### Writing the recursion

> **NOTE:**
>
> **Exercise 3** The recursive [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)
>
> ``` racket
> (pi-sum numerator denominator sum tolerance)
> ```
>
> takes one row of the table as its first three [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument). If the next term, [`numerator`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._numerator%29%29 "numerator in the Racket documentation") divided by [`denominator`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._denominator%29%29 "denominator in the Racket documentation"), is smaller in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) than `tolerance`, `pi-sum` returns [`sum`](https://docs.python.org/3.14/builtins/functions.html#sum "sum in the Python documentation"). Otherwise it calls itself with the next row of the table and the same `tolerance`. Racket’s [`abs`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._abs%29%29 "abs in the Racket documentation") gives the absolute value of a number. Write the step to the next denominator as adding `2`, not `2.0`. Use [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation") to choose between the two cases, and write no loops and no assignments ([`set!`](https://docs.racket-lang.org/reference/set_.html#%28form._%28%28quote._~23~25kernel%29._set%21%29%29 "set! in the Racket documentation")): the recursion does the repeating.
>
> Define `pi-sum`.

> **NOTE:**
>
> **Exercise 4** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)
>
> ``` racket
> (make-pi tolerance)
> ```
>
> calls `pi-sum` on the first row of the table. `make-pi` must *return* its answer, not print it, so that [`(+ (make-pi 0.1) (make-pi 0.1))`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29 "+ in the Racket documentation") works.
>
> Define `make-pi`, so that `(make-pi 0.1)` returns `3.09162380666784` and `(make-pi 0.001)` returns `3.1410926536210413`.

### How fast it converges

> **NOTE:**
>
> **Exercise 5** You can find out how many terms `make-pi` adds up by reasoning about when $4/d$ becomes smaller than the tolerance, or by writing a second [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), such as `pi-count`, that recurses the same way with one more [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) that counts the terms. Keep `pi-sum` as it is, with the four arguments above, since the tests call it.
>
> Give in comments the number of terms that `(make-pi 0.1)` and `(make-pi 0.001)` each add up before they stop, not counting the first term that is too small.

> **NOTE:**
>
> **Exercise 6** Explain in comments how the number of terms grows as the tolerance gets smaller: what happens to the work when you ask for one more correct decimal place?

> **NOTE:**
>
> **Exercise 7** The table starts from `4.0` and `1.0`, not `4` and `1`. Try `(pi-sum 4 1 0 0.1)` in the interactions window.
>
> Give in comments the value `(pi-sum 4 1 0 0.1)` returns, as DrRacket prints it.

> **NOTE:**
>
> **Exercise 8** Explain in comments why the value you found in [Exercise 7](#exr-lab2-7) looks different from the value `(make-pi 0.1)` returns.

## Wrapping up

### Before you submit

Check that your `lab2.rkt`:

- starts with `#lang racket`;
- defines `pi-sum` and `make-pi`, each with a comment saying what it does;
- passes `lab2-test.rkt`;
- has your answers to Exercises [1](#exr-lab2-1), [2](#exr-lab2-2), [5](#exr-lab2-5), [6](#exr-lab2-6), [7](#exr-lab2-7), and [8](#exr-lab2-8) as comments;
- is indented the way DrRacket indents it: select all of it (Ctrl+A, or Cmd+A on a Mac) and press Tab.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Conditionals, in the Racket Guide](https://docs.racket-lang.org/guide/conditionals.html)

> **NOTE:**
>
> Adapted from Kameron Decker Harris’s Lab 2 for CSCI 201 at Western Washington University, Fall 2026.

Back to top
