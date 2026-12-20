# Lab 6

Code

Counting the work recursion does

Published

Last modified: 2026-12-20 12:56:33 (PST)

CSCI 201, Winter 2027. Week 6 lab.

## Purpose

In this lab you write a recursive Racket [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) for the Fibonacci numbers and a second function that counts its calls by the same two cases. You guess a [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) for that count in terms of the Fibonacci numbers, write a version that calls itself once instead of twice, and time the two versions.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Recurrence relations](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-recurrence-relation) and [loop invariants](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant): counting the calls of a recursive function and guessing a formula for the count.
- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): recursive Racket functions.

## Before you start

### The big idea

Two recursive [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) can return the same values and still do very different amounts of work. In this lab you write the Fibonacci numbers two ways, count the calls each way makes, and time both to see the counts show up as [running time](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-running-time).

### What you submit

Submit one file, `lab6.rkt`, on Canvas by the deadline. Start from [`lab6.rkt`](lab6/lab6.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each exercise, such as `;; Exercise 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab6-test.rkt`](lab6/lab6-test.rkt), put it in the same folder as your `lab6.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Rules for this lab

Write every [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with recursion, using [`define`](https://docs.racket-lang.org/reference/define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29 "define in the Racket documentation"), [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation") or [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation"), [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation") and [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation"), arithmetic and comparisons. Do not use loops such as [`for`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29 "for in the Racket documentation"), and do not use mutation such as [`set!`](https://docs.racket-lang.org/reference/set_.html#%28form._%28%28quote._~23~25kernel%29._set%21%29%29 "set! in the Racket documentation").

## Exercises

### The Fibonacci numbers

The [Fibonacci sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-fibonacci-sequence) has ${F_{1}} = 1$, ${F_{2}} = 1$, and ${F_{n}} = {F_{n-1}} + {F_{n-2}}$ for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n \ge 3$, so it begins $1, 1, 2, 3, 5, 8, 13, \ldots$

> **NOTE:**
>
> **Exercise 1** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `fib` takes a [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) `n` and returns ${F_{n}}$, by following the definition directly: it answers `n` of 1 or 2 with 1, and otherwise adds `(fib (- n 1))` and `(fib (- n 2))`.
>
> ``` racket
> (fib 1)  ; returns 1
> (fib 7)  ; returns 13
> ```
>
> Define `fib`.

### Counting the calls

The notes count the calls of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that calls itself twice in [an exercise on the double-minus-one sequence](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#exr-twice-calls). Each call of `fib` with `n` at least 3 makes two more calls, so `(fib n)` makes many calls of `fib` in all.

> **NOTE:**
>
> **Exercise 2** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `fib-calls` takes a [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) `n` and returns the number of calls of `fib` that evaluating `(fib n)` makes, counting the call `(fib n)` itself. For example, `(fib 3)` calls `(fib 2)` and `(fib 1)`, which make no more calls, so `(fib-calls 3)` returns 3.
>
> `fib-calls` does not call `fib`: it follows the same two cases as `fib`, but adds up calls instead of Fibonacci numbers. Ask how many calls `(fib n)` makes when `n` is 1 or 2, and, when `n` is at least 3, how the calls of `(fib n)` are made up of the call itself and the calls that `(fib (- n 1))` and `(fib (- n 2))` make.
>
> Define `fib-calls`.

> **NOTE:**
>
> **Exercise 3** Give a table in comments, with a row for ${F_{n}}$ and a row for `(fib-calls n)`, for $n$ from 1 to 7, with $n$ written across the top.

> **NOTE:**
>
> **Exercise 4** Write in comments a guess at a [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) for `(fib-calls n)` in terms of ${F_{n}}$.

> **NOTE:**
>
> **Exercise 5** Check your guess from [Exercise 4](#exr-lab6-4) at $n = 8$ in comments, using your `fib` and `fib-calls`.

### Calling once instead of twice

`fib` finds the same Fibonacci numbers over and over: `(fib 5)` calls `(fib 3)` twice, and each of those calls `(fib 1)`. A faster way keeps two consecutive Fibonacci numbers, and steps them along together: from ${F_{i}}$ and ${F_{i+1}}$, the next pair is ${F_{i+1}}$ and ${F_{i}} + {F_{i+1}}$.

> **NOTE:**
>
> **Exercise 6** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `fib-iter` takes two numbers `a` and `b` and a [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) `k`. If `k` is 1, it returns `a`. Otherwise it calls itself once, with the next pair, `b` and [`(+ a b)`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29 "+ in the Racket documentation"), and with `k` one less.
>
> ``` racket
> (fib-iter 5 8 1)  ; returns 5
> (fib-iter 5 8 3)  ; returns 13
> ```
>
> Define `fib-iter`.

> **NOTE:**
>
> **Exercise 7** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `fast-fib` takes a [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) `n` and returns ${F_{n}}$, by calling your `fib-iter` from [Exercise 6](#exr-lab6-6) with `a` and `b` both 1, which are ${F_{1}}$ and ${F_{2}}$, and with `k` equal to `n`.
>
> ``` racket
> (fast-fib 7)  ; returns 13
> ```
>
> Define `fast-fib`.

> **NOTE:**
>
> **Exercise 8** Say in comments how many calls of `fib-iter` evaluating `(fast-fib n)` makes, counting the first one, and why.

### Timing the two

Racket’s [`time`](https://docs.racket-lang.org/reference/time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29 "time in the Racket documentation") evaluates an [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression), prints how long it took in milliseconds, and returns its value:

``` racket
(time (fast-fib 30))
```

prints a line such as `cpu time: 0 real time: 0 gc time: 0`, then the value. Look at the `real time`. A time of 0 is not a mistake: it means less than one millisecond.

> **NOTE:**
>
> **Exercise 9** Four calls get timed: [`(time (fib 30))`](https://docs.racket-lang.org/reference/time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29 "time in the Racket documentation"), [`(time (fib 35))`](https://docs.racket-lang.org/reference/time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29 "time in the Racket documentation"), [`(time (fib 40))`](https://docs.racket-lang.org/reference/time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29 "time in the Racket documentation"), and [`(time (fast-fib 40))`](https://docs.racket-lang.org/reference/time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29 "time in the Racket documentation"). They go in the interactions window, not in your `lab6.rkt`, or the tests will evaluate them too. `(fib 40)` may take under a second to several seconds, depending on your computer.
>
> Write down in comments the time each call takes in the interactions window.

> **NOTE:**
>
> **Exercise 10** Say in comments about how many times longer `(fib 40)` takes than `(fib 35)`.

> **NOTE:**
>
> **Exercise 11** Explain the difference between `(fib 40)` and `(fast-fib 40)` in comments by using your [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) from [Exercise 4](#exr-lab6-4) together with your answer to [Exercise 8](#exr-lab6-8).

> **NOTE:**
>
> **Exercise 12** Explain your answer to [Exercise 10](#exr-lab6-10) in comments, using your [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) from [Exercise 4](#exr-lab6-4) and ${F_{40}} / {F_{35}}$.

## Wrapping up

### Before you submit

Check that your `lab6.rkt`:

- starts with `#lang racket`;
- defines `fib`, `fib-calls`, `fib-iter` and `fast-fib`, each with a comment saying what it does;
- uses no loops and no [`set!`](https://docs.racket-lang.org/reference/set_.html#%28form._%28%28quote._~23~25kernel%29._set%21%29%29 "set! in the Racket documentation");
- passes `lab6-test.rkt`;
- has your answers to Exercises [3](#exr-lab6-3), [4](#exr-lab6-4), [5](#exr-lab6-5), and [8](#exr-lab6-8) to [12](#exr-lab6-12) as comments, and no [`time`](https://docs.racket-lang.org/reference/time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29 "time in the Racket documentation") calls.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Running times of recursive algorithms, in the course notes](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#sec-recursive-running-time)

Back to top
