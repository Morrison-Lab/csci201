# Lab 9

Code

Walks in graphs

Published

Last modified: 2026-12-20 12:56:33 (PST)

CSCI 201, Winter 2027. Week 9 lab.

## Purpose

In this lab you store a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) in Racket, write [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that check [walks](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) and [paths](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path), and count the walks between two vertices.

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) and [trees](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree): graphs, walks and paths.
- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): Racket functions on graphs.

## Before you start

### The big idea

A [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) can be stored as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of its edges or as an [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list), and a program needs to turn one into the other. In this lab you build an adjacency list from a list of edges, check whether a list of vertices is a [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) or a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path), and count walks with a recursion that matches the notes’ [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) on [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of the [adjacency matrix](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-matrix).

### What you submit

Submit one file, `lab9.rkt`, on Canvas by the deadline. Start from [`lab9.rkt`](lab9/lab9.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each exercise, such as `;; Exercise 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab9-test.rkt`](lab9/lab9-test.rkt), put it in the same folder as your `lab9.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with recursion, using [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`second`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation"), [`empty`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty%29%29 "empty in the Racket documentation") and [`empty?`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation"). You may use [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation"), [`equal?`](https://docs.racket-lang.org/reference/Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29 "equal? in the Racket documentation"), [`member`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29 "member in the Racket documentation") and [`assoc`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29 "assoc in the Racket documentation"), and as always [`define`](https://docs.racket-lang.org/reference/define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29 "define in the Racket documentation"), [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation") with [`else`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29 "else in the Racket documentation"), [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation"), [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation"), [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation"), arithmetic and comparisons. When [`member`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29 "member in the Racket documentation") finds its element, it returns the rest of the list from that element on, not `#t`, so use it as a test in [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation") or [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation") rather than as the value a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) returns. Do not use [`map`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29 "map in the Racket documentation"), [`filter`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29 "filter in the Racket documentation"), [`foldl`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29 "foldl in the Racket documentation"), [`foldr`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29 "foldr in the Racket documentation"), [`remove-duplicates`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29 "remove-duplicates in the Racket documentation") or [loops](https://en.wikipedia.org/wiki/Control_flow#Loops) such as [`for`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29 "for in the Racket documentation") and [`for/sum`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Fsum%29%29 "for/sum in the Racket documentation"): write out the recursion yourself. You may define helper [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of your own, and you may copy `neighbors` from the notes, as below.

## Exercises

### Storing a graph

Every [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) in this lab is a [simple graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph), with no [loops](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-loop) and no [parallel edges](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-parallel-edges). An **edge [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list)** has one two-element list for each edge, such as `'(1 2)` for the edge ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, with each edge listed once, in either order. An **[adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list)**, as in [the notes](https://morrison-lab.github.io/dsc/chapters/graph-search.html#exr-racket-assoc), has one list for each vertex, which starts with the vertex and goes on with its [neighbors](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent). The notes’ `neighbors` returns the neighbors of a vertex `v` in an adjacency list `G`:

``` racket
(define (neighbors G v)
  (rest (assoc v G)))
```

[Exercise 3](#exr-lab9-3) asks you to copy it, for the later exercises to use.

> **NOTE:**
>
> **Exercise 1** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `others` takes a vertex `v` and an edge [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `E`, and returns the list of the other ends of the edges of `E` that have `v` as an end, in the order the edges appear in `E`. For example:
>
> ``` racket
> (others 'p '((p q) (r s) (t p)))           ; returns '(q t)
> ```
>
> Define `others`.

> **NOTE:**
>
> **Exercise 2** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `adjacency` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `vs` of vertices and an edge list `E`, and returns the [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list) with one list for each vertex of `vs`, in the order of `vs`. For example:
>
> ``` racket
> (adjacency '(p q r) '((p q) (r q)))        ; returns '((p q) (q p r) (r q))
> ```
>
> Define `adjacency`.

### Walks and paths

A [**walk**](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) of length $n$ is a [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) of vertices and edges ${v_{0}}, {e_{1}}, {v_{1}}, \ldots, {e_{n}}, {v_{n}}$ in which each edge ${e_{i}}$ has ends ${v_{i - 1}}$ and ${v_{i}}$. In a [simple graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph), there is only one edge between two [adjacent vertices](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent), so a walk is fixed by its [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of vertices ${v_{0}}, {v_{1}}, \ldots, {v_{n}}$: the list is a walk when each vertex in it is adjacent to the next one. A [**path**](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path) is a walk whose vertices are all different.

> **NOTE:**
>
> **Exercise 3** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `walk?` takes an [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list) `G` and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `vs` of vertices of `G` with at least one element, and returns `#t` if `vs` is a [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) in `G`, and `#f` otherwise. A list of one vertex is a walk of length 0.
>
> ``` racket
> (walk? '((p q) (q p r) (r q)) '(p q r q))  ; returns #t
> (walk? '((p q) (q p r) (r q)) '(p r))      ; returns #f
> ```
>
> Define `walk?`, using `neighbors` from the section Storing a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges), which you copy into your file.

> **NOTE:**
>
> **Exercise 4** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `all-different?` takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) and returns `#t` if no element appears in it twice, and `#f` otherwise.
>
> ``` racket
> (all-different? '(p q r))                  ; returns #t
> ```
>
> Define `all-different?`.

> **NOTE:**
>
> **Exercise 5** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [`path?`](https://docs.racket-lang.org/reference/Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29 "path? in the Racket documentation") takes an [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list) `G` and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `vs` of vertices of `G` with at least one element, and returns `#t` if `vs` is a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path) in `G`, and `#f` otherwise.
>
> ``` racket
> (path? '((p q) (q p r) (r q)) '(p q r q))  ; returns #f
> ```
>
> Define [`path?`](https://docs.racket-lang.org/reference/Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29 "path? in the Racket documentation").

### Counting walks

A [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) of length $k \ge 1$ from $u$ to $v$ starts with a step from $u$ to one of its [neighbors](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent) $w$, and goes on with a walk of length $k - 1$ from $w$ to $v$. So the number of walks of length $k$ from $u$ to $v$ is the sum, over the neighbors $w$ of $u$, of the number of walks of length $k - 1$ from $w$ to $v$.

> **NOTE:**
>
> **Exercise 6** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `count-walks` counts [walks](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk). You define it in [Exercise 7](#exr-lab9-7).
>
> Say in comments what the [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) of `count-walks` is, and justify it by saying how many walks of length 0 there are from `u` to `v`.

> **NOTE:**
>
> **Exercise 7** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `count-walks` takes an [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list) `G`, two vertices `u` and `v` of `G`, and an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) `k` $\ge 0$, and returns the number of [walks](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) of length `k` from `u` to `v`.
>
> ``` racket
> (count-walks '((p q) (q p r) (r q)) 'p 'r 2)  ; returns 1
> (count-walks '((p q) (q p r) (r q)) 'p 'r 3)  ; returns 0
> ```
>
> You will need a helper that goes through a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of [neighbors](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent) and adds up their counts.
>
> Define `count-walks`.

> **NOTE:**
>
> **Exercise 8** The **house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges)** has vertices $1, 2, 3, 4, 5$ and edges ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, ${\mathopen{}\left\{2, 3\right\}\mathclose{}}$, ${\mathopen{}\left\{3, 4\right\}\mathclose{}}$, ${\mathopen{}\left\{4, 1\right\}\mathclose{}}$, ${\mathopen{}\left\{1, 5\right\}\mathclose{}}$ and ${\mathopen{}\left\{2, 5\right\}\mathclose{}}$: a square $1, 2, 3, 4$ with a roof $5$ on the edge ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$.
>
> Define `house` in your `lab9.rkt` as the house graph’s [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list), using `adjacency` with the [vertices](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) in the order 1, 2, 3, 4, 5, and the edges in the order this exercise lists them.

> **NOTE:**
>
> **Exercise 9** Draw the house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) in ASCII art, in a comment, with the roof 5 above the [edge](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$.

> **NOTE:**
>
> **Exercise 10** Say in a comment whether `'(1 5 2 3 4)` is not a [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk), a walk that is not a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path), or a path in the house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges).

> **NOTE:**
>
> **Exercise 11** Say in a comment whether `'(1 2 5 4)` is not a [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk), a walk that is not a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path), or a path in the house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges).

> **NOTE:**
>
> **Exercise 12** Say in a comment whether `'(3 4 1 5 2 3)` is not a [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk), a walk that is not a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path), or a path in the house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges).

> **NOTE:**
>
> **Exercise 13** Count by hand, in comments, the [walks](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) of length 3 from 1 to 2 in the house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges), by listing each one by its [vertices](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges).

> **NOTE:**
>
> **Exercise 14** Use `house` from [Exercise 8](#exr-lab9-8), and do not leave the calls as code in your file.
>
> Check your answers to Exercises [10](#exr-lab9-10) to [12](#exr-lab9-12) by running `walk?` and [`path?`](https://docs.racket-lang.org/reference/Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29 "path? in the Racket documentation") on each of their [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) in DrRacket’s interactions window, and copy each call and its result into a comment.

> **NOTE:**
>
> **Exercise 15** Use `house` from [Exercise 8](#exr-lab9-8), and do not leave the call as code in your file.
>
> Check your count in [Exercise 13](#exr-lab9-13) by running `count-walks` in DrRacket’s interactions window, and copy the call and its result into a comment.

> **NOTE:**
>
> **Exercise 16** The notes prove that [the entries of the powers of the adjacency matrix count walks](https://morrison-lab.github.io/dsc/chapters/walks.html#thm-count-walks). Let $A$ be the house [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges)’s [adjacency matrix](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-matrix), with its rows and columns in the order 1, 2, 3, 4, 5.
>
> Say in comments which entry of which power of $A$ is your count in [Exercise 13](#exr-lab9-13), giving the row, the column, and the power, as “the entry in row $r$ and column $c$ of $A^k$”.

## Wrapping up

### Before you submit

Check that your `lab9.rkt`:

- starts with `#lang racket`;
- defines `others`, `adjacency`, `neighbors`, `walk?`, `all-different?`, [`path?`](https://docs.racket-lang.org/reference/Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29 "path? in the Racket documentation") and `count-walks`, each with a comment saying what it does;
- defines `house`;
- uses none of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the rules forbid;
- passes `lab9-test.rkt`;
- has your answers to Exercises [6](#exr-lab9-6) and [9](#exr-lab9-9) to [16](#exr-lab9-16) as comments.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Graphs in Racket, in the course notes](https://morrison-lab.github.io/dsc/chapters/graph-search.html#sec-racket-graphs)
- [Walks, trails and paths, in the course notes](https://morrison-lab.github.io/dsc/chapters/walks.html#sec-walks)

Back to top
