# Lab 3

Code

Power sets

Published

Last modified: 2026-12-31 10:17:28 (PST)

CSCI 201, Winter 2027. Week 3 lab.

## Purpose

In this lab you store a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and write a recursive Racket [function](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) `sublists` that returns the list of the set’s sublists, one for each [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset). Together the sublists form the set’s [power set](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set). You work out how many subsets a set with $n$ [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) has and explain why. You then write comparison [functions](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) for pairs of sublists. You sort the sublists with them.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- Mathematical [definitions](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition): sets and power sets.
- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): recursive Racket functions on lists.

## Before you start

### The big idea

The [power set](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set) of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) has a recursive description, and a recursive description of a set turns directly into a recursive [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). In this lab you write a function that [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) every [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of a list, then sort the result into a sensible order.

### Submission

Submit one file, `lab3.rkt`, on Canvas by the deadline. Start from [`lab3.rkt`](lab3/lab3.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each exercise, such as `;; Exercise 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab3-test.rkt`](lab3/lab3-test.rkt), put it in the same folder as your `lab3.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with recursion, using [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation") and [`empty?`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation"). Choose between cases with [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation") or [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation"), and compare numbers with [`=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29 "= in the Racket documentation") and [`<`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29 "< in the Racket documentation"). You may name a value with [`let`](https://docs.racket-lang.org/reference/let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29 "let in the Racket documentation"). Do not use [`map`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29 "map in the Racket documentation"), and do not use loops such as [`for`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29 "for in the Racket documentation"): write out the recursion yourself. You may use [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation"), though you need it in only one place, and [`length`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._length%29%29 "length in the Racket documentation") and [`sort`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29 "sort in the Racket documentation"), which the section “Sorting the result” introduces.

## Exercises

### Splitting the subsets

The [**power set**](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set) ${\mathcal{P}\mathopen{}\left(A\right)\mathclose{}}$ of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ is the set of all [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $A$. To [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) the subsets of $A = {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$, pick one element, say $1$, and split the subsets into those without $1$ and those with it: $$\begin{aligned}
A_0 &= {\mathopen{}\left\{\emptyset, {\mathopen{}\left\{2\right\}\mathclose{}}, {\mathopen{}\left\{3\right\}\mathclose{}}, {\mathopen{}\left\{2, 3\right\}\mathclose{}}\right\}\mathclose{}}, \\
A_1 &= {\mathopen{}\left\{{\mathopen{}\left\{1\right\}\mathclose{}}, {\mathopen{}\left\{1, 2\right\}\mathclose{}}, {\mathopen{}\left\{1, 3\right\}\mathclose{}}, {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}\right\}\mathclose{}}.
\end{aligned}$$ Then ${\mathcal{P}\mathopen{}\left(A\right)\mathclose{}} = A_0 \cup A_1$.

The sets in $A_0$ are the subsets of ${\mathopen{}\left\{2, 3\right\}\mathclose{}}$, the set $A$ with $1$ removed, and the sets in $A_1$ are the sets in $A_0$ with $1$ added to each. So the power set has a recursive description: $${\mathcal{P}\mathopen{}\left(A\right)\mathclose{}} =
\begin{cases}
{\mathopen{}\left\{\emptyset\right\}\mathclose{}} & \text{if } A = \emptyset, \\
A_0 \cup A_1 & \text{otherwise,}
\end{cases}$$ where $A_0$ is the power set of $A$ with one element removed, and $A_1$ is $A_0$ with that element added to each set.

> **NOTE:**
>
> **Exercise 1** Give in comments $A_0$ and $A_1$ for $A = {\mathopen{}\left\{a, b, c\right\}\mathclose{}}$, splitting on $a$, worked out by hand.

> **NOTE:**
>
> **Exercise 2** Explain in comments why $A_1$ has exactly as many [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) as $A_0$.

> **NOTE:**
>
> **Exercise 3** Say in comments how many [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) with $n$ [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) has, using your answer to [Exercise 2](#exr-lab3-2).

> **NOTE:**
>
> **Exercise 4** Say in comments how many [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `(sublists '(1 2 3 4 5 6 7 8 9 10))` should return, counting the [empty list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list).

### Building the sublists

> **NOTE:**
>
> **Exercise 5** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `distribute` takes a value `x` and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of lists, and returns the list of lists with `x` added to the front of each. The tests accept the lists in any order.
>
> Define `distribute`, so that `(distribute 7 '((1 2 3) (4 5) (1 1 1)))` returns `'((7 1 2 3) (7 4 5) (7 1 1 1))` and `(distribute 7 '())` returns `'()`.

> **NOTE:**
>
> **Exercise 6** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `sublists` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and returns the list of all its sublists, one for each [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset). Follow the recursive description. If the list is empty, the answer is simple. Otherwise, find the sublists of its [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"). These play the part of $A_0$. Then add its [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") to each of them with `distribute`, which gives $A_1$, and [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation") the two.
>
> Compute $A_0$ once and use it twice: calling `sublists` on the [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation") twice gives the same answer but does the work twice, and the work doubles again at every level. To name a value inside a function, use [`let`](https://docs.racket-lang.org/reference/let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29 "let in the Racket documentation"):
>
> ``` racket
> (let ([name expression])
>   body)
> ```
>
> evaluates `expression` once and lets `body` use `name` for its value. The tests accept the sublists in any order.
>
> Define `sublists`, so that `(sublists '())` returns `'(())`, `(sublists '(1 2))` returns `'(() (2) (1) (1 2))`, and `(sublists '(1 2 3))` returns `'(() (3) (2) (2 3) (1) (1 3) (1 2) (1 2 3))`.

### Sorting the result

The order `sublists` gives is not the order a person would write. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `subsets` should give the same [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), shortest first, and in order within each length:

``` racket
(subsets '(1 2 3 4))
; returns '(() (1) (2) (3) (4) (1 2) (1 3) (1 4) (2 3) (2 4) (3 4)
;           (1 2 3) (1 2 4) (1 3 4) (2 3 4) (1 2 3 4))
```

Racket’s [`sort`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29 "sort in the Racket documentation") takes a list and a two-argument function that says whether its first [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) comes first:

``` racket
(sort '(3 5 2 9 1) <)  ; returns '(1 2 3 5 9)
(sort '(3 5 2 9 1) >)  ; returns '(9 5 3 2 1)
```

> **NOTE:**
>
> **Exercise 7** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `element-ordered?` takes two [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers of the same length, and returns `#t` if they are equal or the first element where they differ is smaller in the first list, and `#f` otherwise.
>
> Define `element-ordered?`, so that `(element-ordered? '(4 7 9) '(4 7 9))` returns `#t`, `(element-ordered? '(1 3 5) '(1 3 4))` returns `#f`, and `(element-ordered? '(1 3 5 8) '(1 3 6 7))` returns `#t`.

> **NOTE:**
>
> **Exercise 8** Racket’s [`length`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._length%29%29 "length in the Racket documentation") gives the number of elements of a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list). The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `length-ordered?` takes two lists of numbers, and returns `#t` if the first is shorter, `#f` if it is longer, and the result of `element-ordered?` if they are the same length.
>
> Define `length-ordered?`, so that `(length-ordered? '(3 4) '(1 2 3))` returns `#t`.

> **NOTE:**
>
> **Exercise 9** You may use Racket’s [`sort`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29 "sort in the Racket documentation"). Sorting only reorders the [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), so `subsets` returns the same lists as `sublists`, in a different order.
>
> Define `subsets`, which sorts the result of `sublists` by passing `length-ordered?` to [`sort`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29 "sort in the Racket documentation") as its second [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument).

## Wrapping up

### Before you submit

Check that your `lab3.rkt`:

- starts with `#lang racket`;
- has your name on its `Name:` line;
- defines `distribute`, `sublists`, `element-ordered?`, `length-ordered?` and `subsets`, each with a comment saying what it does;
- uses no [`map`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29 "map in the Racket documentation") and no loops;
- passes `lab3-test.rkt`;
- has your answers to Exercises [1](#exr-lab3-1), [2](#exr-lab3-2), [3](#exr-lab3-3), and [4](#exr-lab3-4) as comments.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [The power set](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-power-set), in the course notes

> **NOTE:**
>
> Adapted from Kameron Decker Harris’s Lab 3 for CSCI 201 at Western Washington University, Fall 2026.

Back to top
