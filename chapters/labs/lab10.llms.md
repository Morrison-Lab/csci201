# Lab 10

Code

Binary search trees

Published

Last modified: 2026-12-31 14:57:28 (PST)

CSCI 201, Winter 2027. Optional, ungraded practice for week 10, when the lab period is open help for any lab and for Midterm 3.

## Purpose

In this lab you store a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) in Racket, write a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that checks whether it is a [binary search tree](https://en.wikipedia.org/wiki/Binary_search_tree), search such a [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) for a number, insert numbers into it, and sort a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) by building a tree from it. You then compare a tree built from numbers in order with a balanced one.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) and [trees](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree): binary search trees.
- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): Racket functions on trees.

## Before you start

### The big idea

A [binary search tree](#def-binary-search-tree) keeps its [labels](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) in order, so a search can go down one side of the tree and skip the other. In this lab you search a binary search tree, insert labels into one, sort a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) by building a tree from it, and see how the order of the insertions [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) the tree’s [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height), and so how long a search takes.

### Getting started

This lab is optional and ungraded, so you submit nothing. Start from [`lab10.rkt`](lab10/lab10.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each exercise, such as `;; Exercise 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab10-test.rkt`](lab10/lab10-test.rkt), put it in the same folder as your `lab10.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and [trees](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) with recursion, using [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`second`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation"), [`third`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29 "third in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") and [`empty?`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation"). You may use [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation") and [`equal?`](https://docs.racket-lang.org/reference/Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29 "equal? in the Racket documentation"), and as always [`define`](https://docs.racket-lang.org/reference/define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29 "define in the Racket documentation"), [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation"), [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation"), [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation"), [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation"), arithmetic, [`max`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._max%29%29 "max in the Racket documentation") and comparisons such as [`<`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29 "< in the Racket documentation"), [`>`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e%29%29 "> in the Racket documentation") and [`=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29 "= in the Racket documentation"). Do not use [`map`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29 "map in the Racket documentation"), [`filter`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29 "filter in the Racket documentation"), [`foldl`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29 "foldl in the Racket documentation"), [`foldr`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29 "foldr in the Racket documentation"), [`sort`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29 "sort in the Racket documentation") or loops such as [`for`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29 "for in the Racket documentation"): write out the recursion yourself. You may define helper [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of your own, and you may copy `inorder` and `height` from the notes, as below.

## Exercises

### Storing a binary tree

As in [the notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exr-racket-tree), the empty [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) is `'()`, and a tree whose root has the [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) `x`, with left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) `L` and right subtree `R`, is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) [`(list x L R)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation"). So [`(first T)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") is the root’s label, [`(second T)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation") the left subtree and [`(third T)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29 "third in the Racket documentation") the right subtree. In this lab every label is a number.

> **NOTE:**
>
> **Definition 1 (Leaf)** In a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) stored as above, a **leaf** is a vertex whose two [subtrees](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) are both `'()`. So the leaves of a stored [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) are its [leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf) as a [rooted tree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-rooted-tree) in the course notes.

> **NOTE:**
>
> **Example 1 (Leaf)** In the [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `'(4 (1 () ()) (6 () (8 () ())))`, the vertices labelled 1 and 8 are [leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf). The vertex labelled 6 is not a leaf, because its right [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) holds 8.

> **NOTE:**
>
> **Exercise 1** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `leaves` takes a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) and returns its number of [leaves](#def-leaf):
>
> ``` racket
> (leaves '())                              ; returns 0
> (leaves '(5 (2 () ()) (9 (7 () ()) ())))  ; returns 2
> ```
>
> Define `leaves`.

### Binary search trees

> **NOTE:**
>
> **Definition 2 (Binary search tree)** A [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) is a **binary search tree** when, at every vertex, each [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) in its left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) is less than the vertex’s label, and each label in its right subtree is greater than it.

> **NOTE:**
>
> **Example 2 (Binary search tree)** `'(5 (2 () ()) (9 (7 () ()) ()))` is a [binary search tree](#def-binary-search-tree): 2 is less than 5, 7 and 9 are greater than 5, and 7 is less than 9.

So in a [binary search tree](#def-binary-search-tree) no [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) appears twice.

To check that a tree is a binary search tree, it is not enough to compare each vertex with its two children. For example, in `'(5 (2 () ()) (9 (3 () ()) ()))`, 3 is in the left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) of 9, as it should be, but it is also in the right subtree of 5, where it should not be. So Exercises [2](#exr-lab10-2) and [3](#exr-lab10-3) write two helpers that compare a number with every label of a tree.

> **NOTE:**
>
> **Exercise 2** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `all-less?` takes a [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T` and a number `x` and returns whether every [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) of `T` is less than `x`. The empty tree has no labels, so for it `all-less?` returns `#t`.
>
> Define `all-less?`.

> **NOTE:**
>
> **Exercise 3** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `all-greater?` takes a [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T` and a number `x` and returns whether every [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) of `T` is greater than `x`. For the empty tree it returns `#t`, as `all-less?` does.
>
> Define `all-greater?`.

> **NOTE:**
>
> **Exercise 4** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `bst?` takes a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) and returns `#t` if it is a [binary search tree](#def-binary-search-tree), and `#f` otherwise:
>
> ``` racket
> (bst? '(5 (2 () ()) (9 (7 () ()) ())))  ; returns #t
> (bst? '(5 (2 () ()) (9 (3 () ()) ())))  ; returns #f
> ```
>
> Use your `all-less?` and `all-greater?` from Exercises [2](#exr-lab10-2) and [3](#exr-lab10-3).
>
> Define `bst?`.

> **NOTE:**
>
> **Exercise 5** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `bst-member?` takes a number `x` and a [binary search tree](#def-binary-search-tree) `T`, and returns `#t` if `x` is a [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) of `T`, and `#f` otherwise. Use the order: when `x` is less than the root’s label, it can only be in the left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree), so look only there, and similarly on the right.
>
> ``` racket
> (bst-member? 7 '(5 (2 () ()) (9 (7 () ()) ())))  ; returns #t
> (bst-member? 6 '(5 (2 () ()) (9 (7 () ()) ())))  ; returns #f
> ```
>
> Define `bst-member?`.

> **NOTE:**
>
> **Exercise 6** Let the root of `T` be at [level](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-level) 0, as in the notes, and let `T` have [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) $h$. Count each [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) the search looks at once, including `x` itself when the search finds it.
>
> Say in a comment at most how many labels `bst-member?` compares with `x`, in terms of $h$.

### Building a tree

> **NOTE:**
>
> **Exercise 7** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `bst-insert` takes a number `x` and a [binary search tree](#def-binary-search-tree) `T`, and returns the binary search tree with `x` added as a new [leaf](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf) in the place the search for `x` ends, or `T` itself if `x` is a [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) of `T` already:
>
> ``` racket
> (bst-insert 4 '(5 (2 () ()) (9 () ())))  ; returns '(5 (2 () (4 () ())) (9 () ()))
> ```
>
> Define `bst-insert`.

> **NOTE:**
>
> **Exercise 8** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `list->bst` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and inserts them, from first to last, into the empty [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), so that the first number of the list is the root:
>
> ``` racket
> (list->bst '(5 9 2))  ; returns '(5 (2 () ()) (9 () ()))
> ```
>
> Write a helper that takes the list and the tree built so far.
>
> Define `list->bst`.

> **NOTE:**
>
> **Exercise 9** The notes list the [labels](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) of a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) in [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder): first the left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree), then the root, then the right subtree. Copy `inorder` into your `lab10.rkt` from [the notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-racket-traversals), or write your own. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `tree-sort` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and returns the same numbers in increasing order, each once, by building a [binary search tree](#def-binary-search-tree) from the list and listing its labels in inorder:
>
> ``` racket
> (tree-sort '(5 9 2 7 2))  ; returns '(2 5 7 9)
> ```
>
> Define `tree-sort`.

> **NOTE:**
>
> **Exercise 10** Explain in a comment, in two or three sentences, why the [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of a [binary search tree](#def-binary-search-tree) is in increasing order.

### Order matters

> **NOTE:**
>
> **Exercise 11** A [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) with one vertex has [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) 0, and the empty tree has height -1. Copy `height` into your `lab10.rkt` from [the notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-racket-height), or write your own. Let `balanced` be `(list->bst '(40 20 60 10 30 50 70))` and `chain` be `(list->bst '(10 20 30 40 50 60 70))`, and put both definitions in your `lab10.rkt`.
>
> Draw both trees in a comment by hand, as best you can.

> **NOTE:**
>
> **Exercise 12** Compare in a comment the [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) of each [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), as you read it off your drawing from [Exercise 11](#exr-lab10-11), with what `(height balanced)` and `(height chain)` return.

> **NOTE:**
>
> **Exercise 13** Count each [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) the search looks at once, including 70 itself.
>
> Say in a comment how many labels `bst-member?` compares with 70 in each [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), and why.

> **NOTE:**
>
> **Exercise 14** Let $n$ be a whole number at least 1. A [binary search tree](#def-binary-search-tree) built with `list->bst` from the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the numbers $1, 2, \ldots, n$, in that order, looks like `chain`.
>
> Give in a comment its [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height), and say in one sentence why.

> **NOTE:**
>
> **Exercise 15** Say in a comment how many [labels](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) `bst-member?` compares with $n$ in the [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) of [Exercise 14](#exr-lab10-14), and say in one sentence why.

## Wrapping up

### Checking your work

Check that your `lab10.rkt`:

- starts with `#lang racket`;
- defines `leaves`, `all-less?`, `all-greater?`, `bst?`, `bst-member?`, `bst-insert`, `list->bst`, `inorder`, `tree-sort` and `height`, each with a comment saying what it does;
- defines `balanced` and `chain`;
- uses none of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the rules forbid;
- passes `lab10-test.rkt`;
- has your answers to Exercises [6](#exr-lab10-6) and [10](#exr-lab10-10) to [15](#exr-lab10-15) as comments.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Binary trees in Racket, in the course notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#sec-racket-trees)

Back to top
