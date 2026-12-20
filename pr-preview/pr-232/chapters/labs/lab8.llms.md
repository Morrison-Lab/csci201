# Lab 8

Code

Relations as lists of pairs

Published

Last modified: 2026-12-20 01:05:28 (PST)

CSCI 201, Winter 2027. Week 8 lab.

## Purpose

In this lab you store a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) in Racket as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of pairs ([tuples](https://morrison-lab.github.io/mcs/chapters/sets.html#def-tuple) of length two), and write [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that find its [inverse](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-inverse-relation), compose two relations, and test whether a relation is [transitive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-transitive).

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- Mathematical definitions: relations stored as lists of pairs.
- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): Racket functions on relations.

## Before you start

### The big idea

A [finite](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) is a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of pairs, so the recursion you used on lists in [Lab 5](../../chapters/labs/lab5.llms.md) works on relations too. In this lab you write the [inverse](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-inverse-relation) and the [composition of relations](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-relation-composition), then use them to test a relation for transitivity, as a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) in the notes says you can.

### What you submit

Submit one file, `lab8.rkt`, on Canvas by the deadline. Start from [`lab8.rkt`](lab8/lab8.rkt), put your name on its `Name:` line, and write your answers that are not code as comments under its label for each task, such as `;; Task 1`. Give each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you write a comment that starts with `;;` and says what it takes and what it returns.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab8-test.rkt`](lab8/lab8-test.rkt), put it in the same folder as your `lab8.rkt`, open it in DrRacket and click **Run**. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Rules for this lab

Work through [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with recursion, using [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`second`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") and [`empty?`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation"). You may use [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation"), [`equal?`](https://docs.racket-lang.org/reference/Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29 "equal? in the Racket documentation") and [`member`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29 "member in the Racket documentation"), and as always [`define`](https://docs.racket-lang.org/reference/define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29 "define in the Racket documentation"), [`cond`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29 "cond in the Racket documentation"), [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation"), [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation"), [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation") and comparisons. Do not use [`map`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29 "map in the Racket documentation"), [`filter`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29 "filter in the Racket documentation"), [`foldl`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29 "foldl in the Racket documentation"), [`foldr`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29 "foldr in the Racket documentation"), [`remove-duplicates`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29 "remove-duplicates in the Racket documentation") or [loops](https://en.wikipedia.org/wiki/Control_flow#Loops) such as [`for`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29 "for in the Racket documentation") and [`for/and`](https://docs.racket-lang.org/reference/for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Fand%29%29 "for/and in the Racket documentation"): write out the recursion yourself. You may define helper [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of your own.

## Tasks

### Storing a relation

As in [the notes](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exr-racket-member), a [finite](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) is stored as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of two-element lists, one for each pair, with no pair listed twice. For example, the relation “less than” on ${\mathopen{}\left\{1, 2, 3, 4\right\}\mathclose{}}$ is

``` racket
(define lt '((1 2) (1 3) (1 4) (2 3) (2 4) (3 4)))
```

[`(first p)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") and [`(second p)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation") are the two entries of a pair `p`. [`(member x L)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29 "member in the Racket documentation") returns `#f` when `x` is not an element of the list `L`, and something other than `#f` when it is.

#### Task 1

Define `targets`, which takes a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) `R` and a value `a`, and returns the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of every `b` with `(a b)` in `R`, in the order the pairs appear in `R`:

``` racket
(targets '((a x) (b x) (a y)) 'a)  ; returns '(x y)
(targets '((a x) (b x) (a y)) 'c)  ; returns '()
```

### Inverses

The [inverse](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-inverse-relation) ${R^{-1}}$ of a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $R$ reverses each pair of $R$.

#### Task 2

Define `inverse`, which takes a [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) and returns its [inverse](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-inverse-relation), with the pairs in the same order:

``` racket
(inverse '((a x) (b y)))  ; returns '((x a) (y b))
```

#### Task 3

In a comment, say what `(inverse (inverse R))` returns, and why.

### Composition

The [composition](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-relation-composition) $Q \circ R$ of two [relations](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) relates $a$ to $e$ when ${a} \mathrel{R} {b}$ and ${b} \mathrel{Q} {e}$ for some $b$. The relation used first, $R$, is written on the right. Two different pairs of $R$ can give the same pair of $Q \circ R$, so a pair of $Q \circ R$ is added only when it is not there already.

You write [`compose`](https://docs.racket-lang.org/reference/procedures.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._compose%29%29 "compose in the Racket documentation") in three steps.

#### Task 4

Define `add-all`, which takes two [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `L` and `M`, and returns `M` with each element of `L` that is not already in `M` added, in any order:

``` racket
(add-all '(1 2) '(2 3))  ; returns '(1 2 3), in some order
```

#### Task 5

Define `pair-with`, which takes a value `a` and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `L`, and returns the list of the pairs `(a e)`, one for each element `e` of `L`, in order:

``` racket
(pair-with 'a '(x y))  ; returns '((a x) (a y))
```

#### Task 6

Define [`compose`](https://docs.racket-lang.org/reference/procedures.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._compose%29%29 "compose in the Racket documentation"), which takes two [relations](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) `Q` and `R`, and returns $Q \circ R$, with each pair once, in any order:

``` racket
(compose '((x p) (y p)) '((a x) (a y)))  ; returns '((a p))
```

### Testing for transitivity

A [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $R$ is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of a relation $Q$ when every pair of $R$ is a pair of $Q$. The notes prove that [a relation](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#thm-transitive-composition) $R$ on a set is transitive if and only if $R \circ R$ is a subset of $R$.

#### Task 7

Define `subrelation?`, which takes two [relations](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) `R` and `Q`, and returns `#t` if every pair of `R` is a pair of `Q`, and `#f` otherwise:

``` racket
(subrelation? '((a x)) '((b y) (a x)))  ; returns #t
(subrelation? '((a x) (a y)) '((a x)))  ; returns #f
```

#### Task 8

A [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $R$ on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) is [antisymmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-antisymmetric) if ${a} \mathrel{R} {b}$ and ${b} \mathrel{R} {a}$ together imply $a = b$. To test it, go through the pairs $(a, b)$ of `R`, and ask, for each one, whether $a = b$ or $(b, a)$ is not in `R`.

Define `antisymmetric?`, which takes a relation `R` and returns `#t` if it is antisymmetric, and `#f` otherwise:

``` racket
(antisymmetric? '((a a) (a b)))  ; returns #t
(antisymmetric? '((a b) (b a)))  ; returns #f
```

#### Task 9

Let `lt` be the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) “less than” on ${\mathopen{}\left\{1, 2, 3, 4\right\}\mathclose{}}$, as in [Storing a relation](#storing-a-relation), and let `s5` be the relation on ${\mathopen{}\left\{1, 2, 3, 4\right\}\mathclose{}}$ that relates $a$ to $b$ when $a + b = 5$.

Write `s5` as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of pairs, in any order, and put the definitions of `lt` and `s5` in your `lab8.rkt`.

#### Task 10

In a comment, find $\text{lt} \circ\text{lt}$ by hand.

#### Task 11

In a comment, say in words when $\text{lt} \circ\text{lt}$ relates $a$ to $b$.

#### Task 12

In a comment, find $\text{s5} \circ\text{s5}$ by hand.

#### Task 13

In a comment, state what [`compose`](https://docs.racket-lang.org/reference/procedures.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._compose%29%29 "compose in the Racket documentation") returns for `lt` and `lt`, and for `s5` and `s5`, and whether each matches your hand answer. There is no need to paste the output. Its pairs may come out in a different order.

#### Task 14

In a comment, use `subrelation?` and the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) that $R$ is [transitive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-transitive) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $R \circ R$ is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $R$ to decide whether each of `lt` and `s5` is transitive.

#### Task 15

In a comment, use `antisymmetric?` to decide whether each of `lt` and `s5` is [antisymmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-antisymmetric), and for each one that is not, name two pairs that show it.

## Wrapping up

### Before you submit

Check that your `lab8.rkt`:

- starts with `#lang racket`;
- defines `targets`, `inverse`, `add-all`, `pair-with`, [`compose`](https://docs.racket-lang.org/reference/procedures.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._compose%29%29 "compose in the Racket documentation"), `subrelation?` and `antisymmetric?`, each with a comment saying what it does;
- defines `lt` and `s5`;
- uses none of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the rules forbid;
- passes `lab8-test.rkt`;
- has your answers to Tasks 3 and 10 to 15 as comments.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [Relations in Racket, in the course notes](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#sec-racket-relations)

Back to top
