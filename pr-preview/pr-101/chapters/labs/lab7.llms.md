# Lab 7

Code

Walks in graphs

Published

Last modified: 2026-12-09 15:20:30 (PST)

CSCI 201, Winter 2027. Week 9 lab.

## The big idea

A graph can be stored as a list of its edges or as an adjacency list, and a program needs to turn one into the other. In this lab you build an adjacency list from a list of edges, check whether a list of vertices is a walk or a path, and count walks with a recursion that matches the notes’ theorem on powers of the adjacency matrix.

## What you submit

Submit one file, `lab7.rkt`, on Canvas by the deadline. Start from [`lab7.rkt`](lab7/lab7.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each task, such as `;; Task 1`. Give each function you write a comment that starts with `;;` and says what it takes and what it returns.

## Checking your work

Download [`lab7-test.rkt`](lab7/lab7-test.rkt), put it in the same folder as your `lab7.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing; otherwise it names each test that failed, including one for each function you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

## Rules for this lab

Work through lists with recursion, using `first`, `second`, `rest`, `cons`, `list` and `empty?`. You may use `append`, `equal?`, `member` and `assoc`, and as always `define`, `cond`, `if`, `and`, `or`, `not`, arithmetic and comparisons. Do not use `map`, `filter`, `foldl`, `foldr`, `remove-duplicates` or loops such as `for` and `for/sum`: write out the recursion yourself. You may define helper functions of your own, and you may copy `neighbors` from the notes, as below.

## Storing a graph

Every graph in this lab is a simple graph, with no loops and no parallel edges. An **edge list** has one two-element list for each edge, such as `'(1 2)` for the edge ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, with each edge listed once, in either order. An **adjacency list**, as in [the notes](https://morrison-lab.github.io/dsc/chapters/graphs.html#exr-racket-assoc), has one list for each vertex, which starts with the vertex and goes on with its neighbors. The notes’ `neighbors` returns the neighbors of a vertex `v` in an adjacency list `G`:

``` racket
(define (neighbors G v)
  (rest (assoc v G)))
```

Task 3 asks you to copy it, for the later tasks to use.

### Task 1

The function `others` takes a vertex `v` and an edge list `E`, and returns the list of the other ends of the edges of `E` that have `v` as an end, in the order the edges appear in `E`. For example:

``` racket
(others 'p '((p q) (r s) (t p)))           ; returns '(q t)
```

Define `others`.

### Task 2

The function `adjacency` takes a list `vs` of vertices and an edge list `E`, and returns the adjacency list with one list for each vertex of `vs`, in the order of `vs`. For example:

``` racket
(adjacency '(p q r) '((p q) (r q)))        ; returns '((p q) (q p r) (r q))
```

Define `adjacency`.

## Walks and paths

A [**walk**](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-walk) of length $n$ is a sequence of vertices and edges $v_0, e_1, v_1, \ldots, e_n, v_n$ in which each edge $e_i$ has ends $v_{i - 1}$ and $v_i$. In a simple graph, there is only one edge between two adjacent vertices, so a walk is fixed by its list of vertices $v_0, v_1, \ldots, v_n$: the list is a walk when each vertex in it is adjacent to the next one. A [**path**](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-path) is a walk whose vertices are all different.

### Task 3

First, copy `neighbors` from the section Storing a graph into your file, for `walk?` to use.

The function `walk?` takes an adjacency list `G` and a list `vs` of vertices of `G` with at least one element, and returns `#t` if `vs` is a walk in `G`, and `#f` otherwise. A list of one vertex is a walk of length 0.

``` racket
(walk? '((p q) (q p r) (r q)) '(p q r q))  ; returns #t
(walk? '((p q) (q p r) (r q)) '(p r))      ; returns #f
```

Define `walk?`.

### Task 4

The function `all-different?` takes a list and returns `#t` if no element appears in it twice, and `#f` otherwise.

``` racket
(all-different? '(p q r))                  ; returns #t
```

Define `all-different?`.

### Task 5

The function `path?` takes an adjacency list `G` and a list `vs` of vertices of `G` with at least one element, and returns `#t` if `vs` is a path in `G`, and `#f` otherwise.

``` racket
(path? '((p q) (q p r) (r q)) '(p q r q))  ; returns #f
```

Define `path?`.

## Counting walks

A walk of length $k \ge 1$ from $u$ to $v$ starts with a step from $u$ to one of its neighbors $w$, and goes on with a walk of length $k - 1$ from $w$ to $v$. So the number of walks of length $k$ from $u$ to $v$ is the sum, over the neighbors $w$ of $u$, of the number of walks of length $k - 1$ from $w$ to $v$.

### Task 6

The function `count-walks` counts walks. You define it in Task 7. In comments, say what the base case of `count-walks` is, and justify it by saying how many walks of length 0 there are from `u` to `v`.

### Task 7

The function `count-walks` takes an adjacency list `G`, two vertices `u` and `v` of `G`, and an integer `k` $\ge 0$, and returns the number of walks of length `k` from `u` to `v`.

``` racket
(count-walks '((p q) (q p r) (r q)) 'p 'r 2)  ; returns 1
(count-walks '((p q) (q p r) (r q)) 'p 'r 3)  ; returns 0
```

You will need a helper that goes through a list of neighbors and adds up their counts.

Define `count-walks`.

### Task 8

The **house graph** has vertices $1, 2, 3, 4, 5$ and edges ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, ${\mathopen{}\left\{2, 3\right\}\mathclose{}}$, ${\mathopen{}\left\{3, 4\right\}\mathclose{}}$, ${\mathopen{}\left\{4, 1\right\}\mathclose{}}$, ${\mathopen{}\left\{1, 5\right\}\mathclose{}}$ and ${\mathopen{}\left\{2, 5\right\}\mathclose{}}$: a square $1, 2, 3, 4$ with a roof $5$ on the edge ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$.

In your `lab7.rkt`, define `house` as its adjacency list, using `adjacency` with the vertices in the order 1, 2, 3, 4, 5.

### Task 9

In a comment, draw the house graph in ASCII art, with the roof 5 above the edge ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$.

### Task 10

In a comment, say whether `'(1 5 2 3 4)` is not a walk, a walk that is not a path, or a path in the house graph.

### Task 11

In a comment, say whether `'(1 2 5 1)` is not a walk, a walk that is not a path, or a path in the house graph.

### Task 12

In a comment, say whether `'(3 4 1 5 2 3)` is not a walk, a walk that is not a path, or a path in the house graph.

### Task 13

In comments, count, by hand, the walks of length 3 from 1 to 2 in the house graph, by listing each one by its vertices.

### Task 14

Use `house` from Task 8. To check your answers to Tasks 10 to 12, run `walk?` and `path?` on each of their lists in DrRacket’s interactions window, and copy each call and its result into a comment. Do not leave the calls as code in your file.

### Task 15

Use `house` from Task 8. To check your count in Task 13, run `count-walks` in DrRacket’s interactions window, and copy the call and its result into a comment. Do not leave the call as code in your file.

### Task 16

The notes prove that [the entries of the powers of the adjacency matrix count walks](https://morrison-lab.github.io/dsc/chapters/graphs.html#thm-count-walks).

In comments, say which entry of which power of the house graph’s adjacency matrix is your count in Task 13. Give the row, the column and the power, as “the entry in row $r$ and column $c$ of $A^k$”, where $A$ is that matrix, with its rows and columns in the order 1, 2, 3, 4, 5.

## Before you submit

Check that your `lab7.rkt`:

- starts with `#lang racket`;
- defines `others`, `adjacency`, `neighbors`, `walk?`, `all-different?`, `path?` and `count-walks`, each with a comment saying what it does;
- defines `house`;
- uses none of the functions the rules forbid;
- passes `lab7-test.rkt`;
- has your answers to Tasks 6 and 9 to 16 as comments.

## Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Graphs in Racket, in the course notes](https://morrison-lab.github.io/dsc/chapters/graphs.html#sec-racket-graphs)
- [Walks, trails and paths, in the course notes](https://morrison-lab.github.io/dsc/chapters/graphs.html#sec-walks)

Back to top
