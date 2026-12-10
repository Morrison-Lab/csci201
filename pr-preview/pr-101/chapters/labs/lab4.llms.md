# Lab 4

Code

Recursion on lists

Published

Last modified: 2026-12-10 13:47:41 (PST)

CSCI 201, Winter 2027. Week 5 lab.

## The big idea

A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) is either empty, or a first element followed by the rest of the list. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on lists can follow the same two cases: answer the empty list directly, and otherwise combine the first element with the answer for the rest. In this lab you write five functions this way, ending with a sorting [algorithm](https://morrison-lab.github.io/mcs/chapters/functions.html#def-algorithm).

## What you submit

Submit one file, `lab4.rkt`, on Canvas by the deadline. Start from [`lab4.rkt`](lab4/lab4.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each task, such as `;; Task 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

## Checking your work

Download [`lab4-test.rkt`](lab4/lab4-test.rkt), put it in the same folder as your `lab4.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing; otherwise it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

## Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with recursion, using `first`, `rest`, `cons`, `list` and `empty?`. You may use `append` and `equal?`, and as always `define`, `cond`, `if`, arithmetic and comparisons such as `<=`. Do not use `map`, `filter`, `foldl`, `foldr` or loops such as `for`, and do not use Racket’s own `reverse`, `remove`, `remove*` or `sort`: write out the recursion yourself.

## Three questions

The course notes give [three questions for writing a recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion): which [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) it answers directly (the **[base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)**), which smaller input it calls itself on (the **recursive call**), and how it turns that call’s result into its own answer (the **combination**). For a function on [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), the base case is usually the empty list, and the recursive call is usually on the `rest`.

### Task 1

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `sum-list` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and returns their sum:

``` racket
(sum-list '(1 2 3 4))  ; returns 10
(sum-list '())         ; returns 0
```

In comments, answer the three questions for `sum-list`.

### Task 2

Define `sum-list`.

## Leaving elements out

### Task 3

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `remove-all` takes a value `x` and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), and returns the list with every element equal to `x` left out, keeping the other elements in their order:

``` racket
(remove-all 3 '(3 1 3 2 3))  ; returns '(1 2)
(remove-all 'b '(a b c b))   ; returns '(a c)
(remove-all 9 '(1 2 3))      ; returns '(1 2 3)
```

Use `equal?` to compare an element with `x`. Your function has two cases for a list that is not empty: one when its first element equals `x`, and one when it does not.

Define `remove-all`.

## Reversing a list

### Task 4

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `rev` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and returns its elements in the opposite order:

``` racket
(rev '(1 2 3))          ; returns '(3 2 1)
(rev '((1 2) (3 4) 5))  ; returns '(5 (3 4) (1 2))
(rev '())               ; returns '()
```

Reverse the `rest`, then put the `first` element at the end with `append`. `append` joins two lists, so the element must be in a list of its own: `(list 1)` is `'(1)`.

Define `rev`.

### Task 5

In comments, trace `(rev '(1 2 3))` by hand, writing one line for each step, as the notes do for [appending two lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#exm-append): first replace each call to `rev` by what it returns in terms of a smaller call, down to `(rev '())`, then evaluate the `append`s, innermost first. A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) such as `(list 3)` may stay as it is until an `append` joins it.

### Task 6

In comments, say how many calls to `rev` evaluating `(rev '(1 2 3))` makes, counting the first one.

## Sorting by inserting

A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers is **sorted** when each element is less than or equal to the one after it, such as `'(2 4 4 6)`. To sort a list, sort its `rest`, then put its `first` element into the right place in that sorted list.

### Task 7

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `insert` takes a number `x` and a sorted [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers, and returns the sorted list with `x` added in its place:

``` racket
(insert 5 '(2 4 6))  ; returns '(2 4 5 6)
(insert 9 '(2 4 6))  ; returns '(2 4 6 9)
(insert 4 '(2 4 6))  ; returns '(2 4 4 6)
```

Ask whether `x` belongs before the first element of the list; if not, it goes somewhere in the `rest`.

Define `insert`.

### Task 8

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `insertion-sort` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and returns the same numbers, sorted:

``` racket
(insertion-sort '(5 3 5 1 3))  ; returns '(1 3 3 5 5)
```

Use your `insert` from Task 7.

Define `insertion-sort`.

## Before you submit

Check that your `lab4.rkt`:

- starts with `#lang racket`;
- defines `sum-list`, `remove-all`, `rev`, `insert` and `insertion-sort`, each with a comment saying what it does;
- uses none of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the rules forbid;
- passes `lab4-test.rkt`;
- has your answers to Task 1, the trace for Task 5 and the count for Task 6 as comments.

## Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Lists, in the course notes](https://morrison-lab.github.io/mcs/chapters/recursion.html#sec-lists)

Back to top
