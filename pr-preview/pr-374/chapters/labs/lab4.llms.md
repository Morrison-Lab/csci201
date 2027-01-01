# Lab 4

Code

Recursion on lists

Published

Last modified: 2027-01-01 11:08:48 (PST)

CSCI 201, Winter 2027. Week 4 lab.

## Purpose

In this lab you write recursive Racket [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list): you add up a list, remove every copy of a value, reverse a list, and sort a list by inserting. For the function that adds up a list you answer three questions that guide its design. You also trace the reversal by hand.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): recursive Racket functions on lists.

## Before you start

### The big idea

A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) is either empty, or a first element followed by the rest of the list. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on lists can follow the same two cases: answer the empty list directly, and otherwise combine the first element with the answer for the rest. In this lab you write five functions this way, ending with a sorting [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm).

### Submission

Submit one file, `lab4.rkt`, on Canvas by the deadline. Start from [`lab4.rkt`](lab4/lab4.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each exercise, such as `;; Exercise 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab4-test.rkt`](lab4/lab4-test.rkt), put it in the same folder as your `lab4.rkt`, open it in DrRacket, and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with recursion, using [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") and [`empty?`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation"). You may use [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation") and [`equal?`](https://docs.racket-lang.org/reference/Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29 "equal? in the Racket documentation"), and as always [`define`](https://docs.racket-lang.org/reference/define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29 "define in the Racket documentation"), [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation"), [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation"), arithmetic and comparisons such as [`<=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29 "<= in the Racket documentation"). Do not use [`map`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29 "map in the Racket documentation"), [`filter`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29 "filter in the Racket documentation"), [`foldl`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29 "foldl in the Racket documentation"), [`foldr`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29 "foldr in the Racket documentation") or loops such as [`for`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29 "for in the Racket documentation"), and do not use Racket’s own [`reverse`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._reverse%29%29 "reverse in the Racket documentation"), [`remove`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29 "remove in the Racket documentation"), [`remove*`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29 "remove* in the Racket documentation") or [`sort`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29 "sort in the Racket documentation"): write out the recursion yourself.

## Exercises

### Three questions

The course notes give [three questions for writing a recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion): which [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) it answers directly (the **[base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)**), which smaller input it calls itself on (the **recursive call**), and how it turns that call’s result into its own answer (the **combination**). For a function on [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), the base case is usually the empty list, and the recursive call is usually on the [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation").

> **NOTE:**
>
> **Exercise 1** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `sum-list` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and returns their sum:
>
> ``` racket
> (sum-list '(1 2 3 4))  ; returns 10
> (sum-list '())         ; returns 0
> ```
>
> Answer the three questions for `sum-list` in comments.

> **NOTE:**
>
> **Exercise 2** Define `sum-list`, so that it returns the sums that [Exercise 1](#exr-lab4-1) shows.

### Leaving elements out

> **NOTE:**
>
> **Exercise 3** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `remove-all` takes a value `x` and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), and returns the list with every element equal to `x` left out, keeping the other elements in their order:
>
> ``` racket
> (remove-all 3 '(3 1 3 2 3))  ; returns '(1 2)
> (remove-all 'b '(a b c b))   ; returns '(a c)
> (remove-all 9 '(1 2 3))      ; returns '(1 2 3)
> ```
>
> Use [`equal?`](https://docs.racket-lang.org/reference/Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29 "equal? in the Racket documentation") to compare an element with `x`. Your function has two cases for a list that is not empty: one when its first element equals `x`, and one when it does not.
>
> Define `remove-all`.

### Reversing a list

> **NOTE:**
>
> **Exercise 4** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `rev` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and returns its elements in the opposite order:
>
> ``` racket
> (rev '(1 2 3))          ; returns '(3 2 1)
> (rev '((1 2) (3 4) 5))  ; returns '(5 (3 4) (1 2))
> (rev '())               ; returns '()
> ```
>
> Reverse the [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), then put the [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") element at the end with [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation"). [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation") joins two lists, so the element must be in a list of its own: [`(list 1)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") is `'(1)`.
>
> Define `rev`.

> **NOTE:**
>
> **Exercise 5** A trace by hand has one line for each step, as the notes’ trace of [appending two lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#exm-append) does: it first replaces each call to `rev` by what it returns in terms of a smaller call, down to `(rev '())`, and then evaluates the [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation")s, innermost first. A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) such as [`(list 3)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") may stay as it is until an [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation") joins it.
>
> Give a trace of `(rev '(1 2 3))` by hand in comments.

> **NOTE:**
>
> **Exercise 6** Say in comments how many calls to `rev` evaluating `(rev '(1 2 3))` makes, counting the first one.

### Sorting by inserting

A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers is **sorted** when each element is less than or equal to the one after it, such as `'(2 4 4 6)`. To sort a list, sort its [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), then put its [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") element into the right place in that sorted list.

> **NOTE:**
>
> **Exercise 7** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `insert` takes a number `x` and a sorted [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers, and returns the sorted list with `x` added in its place:
>
> ``` racket
> (insert 5 '(2 4 6))  ; returns '(2 4 5 6)
> (insert 9 '(2 4 6))  ; returns '(2 4 6 9)
> (insert 4 '(2 4 6))  ; returns '(2 4 4 6)
> ```
>
> Ask whether `x` belongs before the first element of the list. If not, it goes somewhere in the [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation").
>
> Define `insert`.

> **NOTE:**
>
> **Exercise 8** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `insertion-sort` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and returns the same numbers, sorted:
>
> ``` racket
> (insertion-sort '(5 3 5 1 3))  ; returns '(1 3 3 5 5)
> ```
>
> Define `insertion-sort`, using your `insert` from [Exercise 7](#exr-lab4-7).

## Wrapping up

### Before you submit

Check that your `lab4.rkt`:

- starts with `#lang racket`;
- defines `sum-list`, `remove-all`, `rev`, `insert` and `insertion-sort`, each with a comment saying what it does;
- uses none of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the rules forbid;
- passes `lab4-test.rkt`;
- has your answers to Exercises [1](#exr-lab4-1), [5](#exr-lab4-5), and [6](#exr-lab4-6) as comments.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Lists, in the course notes](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-lists)

Back to top
