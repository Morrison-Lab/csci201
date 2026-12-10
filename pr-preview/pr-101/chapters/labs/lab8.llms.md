# Lab 8

Code

Binary search trees

Published

Last modified: 2026-12-10 13:47:41 (PST)

CSCI 201, Winter 2027. Week 10 lab.

## The big idea

A binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) keeps its [labels](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) in order, so a search can go down one side of the tree and skip the other. In this lab you search a binary search tree, insert labels into one, sort a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) by building a tree from it, and see how the order of the insertions [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) the tree’s [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height), and so how long a search takes.

## What you submit

Submit one file, `lab8.rkt`, on Canvas by the deadline. Start from [`lab8.rkt`](lab8/lab8.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each task, such as `;; Task 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

## Checking your work

Download [`lab8-test.rkt`](lab8/lab8-test.rkt), put it in the same folder as your `lab8.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing; otherwise it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

## Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and [trees](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) with recursion, using `first`, `second`, `third`, `rest`, `cons`, `list` and `empty?`. You may use `append` and `equal?`, and as always `define`, `cond`, `if`, `and`, `or`, `not`, arithmetic, `max` and comparisons such as `<`. Do not use `map`, `filter`, `foldl`, `foldr`, `sort` or loops such as `for`: write out the recursion yourself. You may define helper [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of your own, and you may copy `inorder` and `height` from the notes, as below.

## Storing a binary tree

As in [the notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exr-racket-tree), the empty [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) is `'()`, and a tree whose root has the [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) `x`, with left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) `L` and right subtree `R`, is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `(list x L R)`. So `(first T)` is the root’s label, `(second T)` the left subtree and `(third T)` the right subtree. In this lab every label is a number.

### Task 1

A [**leaf**](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf) is a vertex with no children: in a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree), a vertex whose two [subtrees](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) are both empty. Define `leaves`, which takes a binary tree and returns its number of leaves:

``` racket
(leaves '())                              ; returns 0
(leaves '(5 (2 () ()) (9 (7 () ()) ())))  ; returns 2
```

## Binary search trees

A [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) is a **binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree)** when, at every vertex, each [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) in its left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) is less than the vertex’s label, and each label in its right subtree is greater than it. So no label appears twice. For example, `'(5 (2 () ()) (9 (7 () ()) ()))` is a binary search tree: 2 is less than 5, 7 and 9 are greater than 5, and 7 is less than 9.

To check that a tree is a binary search tree, it is not enough to compare each vertex with its two children. For example, in `'(5 (2 () ()) (9 (3 () ()) ()))`, 3 is in the left subtree of 9, as it should be, but it is also in the right subtree of 5, where it should not be. So Tasks 2 and 3 write two helpers that compare a number with every label of a tree.

### Task 2

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `all-less?` takes a [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T` and a number `x` and returns whether every [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) of `T` is less than `x`.

Define `all-less?`.

### Task 3

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `all-greater?` takes a [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T` and a number `x` and returns whether every [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) of `T` is greater than `x`.

Define `all-greater?`.

### Task 4

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `bst?` takes a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) and returns `#t` if it is a binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), and `#f` otherwise:

``` racket
(bst? '(5 (2 () ()) (9 (7 () ()) ())))  ; returns #t
(bst? '(5 (2 () ()) (9 (3 () ()) ())))  ; returns #f
```

Use your `all-less?` and `all-greater?` from Tasks 2 and 3.

Define `bst?`.

### Task 5

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `bst-member?` takes a number `x` and a binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T`, and returns `#t` if `x` is a [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) of `T`, and `#f` otherwise. Use the order: when `x` is less than the root’s label, it can only be in the left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree), so look only there, and similarly on the right.

``` racket
(bst-member? 7 '(5 (2 () ()) (9 (7 () ()) ())))  ; returns #t
(bst-member? 6 '(5 (2 () ()) (9 (7 () ()) ())))  ; returns #f
```

Define `bst-member?`.

### Task 6

Let the root of `T` be at [level](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-level) 0, as in the notes, and let `T` have [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) $h$. Count each [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) the search looks at once, including `x` itself when the search finds it.

In a comment, say at most how many labels `bst-member?` compares with `x`.

## Building a tree

### Task 7

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `bst-insert` takes a number `x` and a binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T`, and returns the binary search tree with `x` added as a new [leaf](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf) in the place the search for `x` ends, or `T` itself if `x` is a [label](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) of `T` already:

``` racket
(bst-insert 4 '(5 (2 () ()) (9 () ())))  ; returns '(5 (2 () (4 () ())) (9 () ()))
```

Define `bst-insert`.

### Task 8

The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `list->bst` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and inserts them, from first to last, into the empty [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), so that the first number of the list is the root:

``` racket
(list->bst '(5 9 2))  ; returns '(5 (2 () ()) (9 () ()))
```

Write a helper that takes the list and the tree built so far.

Define `list->bst`.

### Task 9

The notes list the [labels](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) of a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) in [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder): first the left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree), then the root, then the right subtree. Copy `inorder` into your `lab8.rkt` from [the notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-racket-traversals). The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `tree-sort` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers and returns the same numbers in increasing order, each once, by building a binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) from the list and listing its labels in inorder:

``` racket
(tree-sort '(5 9 2 7 2))  ; returns '(2 5 7 9)
```

Define `tree-sort`.

### Task 10

In two or three sentences, in a comment, explain why the [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of a binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) is in increasing order.

## Order matters

### Task 11

A [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) with one vertex has [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) 0, and the empty tree has height -1. Copy `height` into your `lab8.rkt` from [the notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-racket-height). Let `balanced` be `(list->bst '(40 20 60 10 30 50 70))` and `chain` be `(list->bst '(10 20 30 40 50 60 70))`, and put both definitions in your `lab8.rkt`.

In a comment, draw both trees by hand, as best you can, and give the height of each.

### Task 12

Check your [heights](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) from Task 11 with `height`.

In a comment, write what `(height balanced)` and `(height chain)` return.

### Task 13

In a comment, say how many [labels](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) `bst-member?` compares with 70 in each [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), and why. Count each label the search looks at once, including 70 itself.

### Task 14

A binary search [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) built from the numbers 1 to $n$ in increasing order looks like `chain`.

In a comment, give its [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height).

### Task 15

In a comment, say how many [labels](https://morrison-lab.github.io/mcs/chapters/sets.html#def-label) `bst-member?` compares with $n$ in the [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) of Task 14.

## Before you submit

Check that your `lab8.rkt`:

- starts with `#lang racket`;
- defines `leaves`, `all-less?`, `all-greater?`, `bst?`, `bst-member?`, `bst-insert`, `list->bst`, `inorder`, `tree-sort` and `height`, each with a comment saying what it does;
- defines `balanced` and `chain`;
- uses none of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the rules forbid;
- passes `lab8-test.rkt`;
- has your answers to Tasks 6 and 10 to 15 as comments.

## Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Binary trees in Racket, in the course notes](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#sec-racket-trees)

Back to top
