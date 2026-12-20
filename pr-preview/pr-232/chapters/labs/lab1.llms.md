# Lab 1

Code

Racket basics and functions

Published

Last modified: 2026-12-20 11:35:57 (PST)

CSCI 201, Winter 2027. Week 1 lab.

## Purpose

In this lab you write your first [Racket expressions](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-racket-expression) and [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), [predicates](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) built with [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), and functions on [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) built from [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation") and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").

For each [course outcome](https://morrison-lab.github.io/csci201/chapters/syllabus.html#course-outcomes) this lab counts toward, here is the part this lab practices:

- [Functional style](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming): Racket expressions, predicates and functions on lists.

## Before you start

### The big idea

Racket is the programming language of this course’s labs. A mathematical [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) can be written as a Racket function. This course uses [functional programming](https://morrison-lab.github.io/ifp/chapters/pure-functions.html#def-functional-programming) to write four mathematical ideas as Racket code, so that the code has the same form as the mathematical definition:

- computation;
- functions;
- [predicates](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate);
- recursion.

### Start with Worksheet 0

Worksheet 0 is this week’s worksheet, handed out on paper in the lab. The lab session starts with it, for about 20 minutes. Work it with your classmates before you open DrRacket, and then use DrRacket to check your answers.

### What you submit

Submit one file, `lab1.rkt`, on Canvas by the deadline. Start from [`lab1.rkt`](lab1/lab1.rkt), which begins with the line

``` racket
#lang racket
```

Put your name on its `Name:` line. Write your written answers and reflections as comments in that file, under its label for each exercise, such as `;; Exercise 1`. The examples on this page that are not exercises, such as `above-zero?`, are for trying out. You need not copy them into your file. A comment in Racket starts with a semicolon and runs to the end of the line.

The syllabus’s rules on [collaboration and AI tools](https://morrison-lab.github.io/csci201/chapters/syllabus.html#collaboration-and-ai-tools) apply. You may use AI tools on this assignment, including for writing answers and code. AI tools are not allowed on exams, and students who rely heavily on them often struggle there. My advice is to use them like a tutor: ask for hints, not for answers. Naming the AI tools that you used is a request, not a graded rule.

You may copy into your file any code that the lab page gives you or tells you to copy from the course notes. On the `AI tools used` line at the top of your file, after the colon, please name each AI tool that you used, or write `none`.

### Checking your work

Download [`lab1-test.rkt`](lab1/lab1-test.rkt), put it in the same folder as your `lab1.rkt`, open it in DrRacket and click **Run**. It runs your [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on the examples below and more. If every test passes, it prints nothing. Otherwise, it names each test that failed, including one for each function you have not defined yet. Passing the tests does not by itself mean your answers are right: the TA also reads your file.

### Learning goals

After this lab you should be able to:

- use DrRacket to write, run and save a Racket program;
- evaluate simple [Racket expressions](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-racket-expression) written in [prefix notation](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-racket-expression);
- define simple Racket [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function);
- write [predicates](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) as Racket functions;
- use the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) [operations](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operation) [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") and [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation");
- explain how a Racket function relates to a mathematical function.

### The DrRacket window

DrRacket has two main areas:

- the **definitions window**, where you write and save your program;
- the **interactions window**, where you evaluate [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) and try out your [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).

For example, if the definitions window holds

``` racket
#lang racket

(define (square x)
  (* x x))
```

then after you click **Run**, typing `(square 5)` in the interactions window displays `25`.

The usual way to work is:

1.  write function definitions in the definitions window;
2.  click **Run**;
3.  try your functions in the interactions window;
4.  fix any errors, and repeat.

If you change the definitions window, click **Run** again before you test: until you do, DrRacket keeps using the old version of your code.

## Exercises

### Part 0: getting started

Open DrRacket, type `#lang racket` in the definitions window, and click **Run**. Then try each of these [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in the interactions window:

``` racket
(+ 3 5)
(* 2 4)
(+ (* 3 2) 4)
(- 10 3)
(/ 12 4)
```

Racket writes the [operation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operation) first, before its operands: this is called **[prefix notation](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-racket-expression)**. So $3 + 5$ is written [`(+ 3 5)`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29 "+ in the Racket documentation").

> **NOTE:**
>
> **Exercise 1** Give the value of each [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) above in comments in your `lab1.rkt`, for example `;; (+ 3 5) is 8`.

> **NOTE:**
>
> **Exercise 2** Try this [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression), which is not correct:
>
> ``` racket
> (10 + 20)
> ```
>
> Explain in one or two sentences in comments why it gives an error.

> **NOTE:**
>
> **Exercise 3** Try this [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression), which is not correct either:
>
> ``` racket
> (+ (10) 20)
> ```
>
> Explain in one or two sentences in comments why it gives an error.

### Part 1: expressions and functions

In mathematics we might write the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f(x) = x + 1$. In Racket we write

``` racket
(define (add-one x)
  (+ x 1))
```

After clicking **Run**, try `(add-one 5)` and `(add-one -1)`.

Here is another example, which takes one [input](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) $x$ and returns $2x$:

``` racket
(define (double x)
  (* 2 x))
```

> **NOTE:**
>
> **Exercise 4** Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `square`, which returns $x^2$, so that `(square 5)` returns `25`.

> **NOTE:**
>
> **Exercise 5** Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `triple`, which returns $3x$, so that `(triple 4)` returns `12`.

> **NOTE:**
>
> **Exercise 6** Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `average`, which takes two numbers $x$ and $y$ and returns their average, so that `(average 4 10)` returns `7`.

### Part 2: conditionals and predicates

Racket writes true as `#t` and false as `#f`. A Racket [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that returns `#t` or `#f` can express a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate). By custom, the name of such a function ends in a question mark.

For example, the predicate $P(x)$: “$x > 0$” becomes this Racket function:

``` racket
(define (above-zero? x)
  (> x 0))
```

Try `(above-zero? 5)`, `(above-zero? -2)` and `(above-zero? 0)`.

Racket combines true-or-false values with [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation") and [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation"), as logic combines [statements](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) with $\land$, $\lor$ and $\lnot$: for example, [`(and (> x 0) (< x 5))`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation") is true exactly when $0 < x < 5$. Racket writes $=$ as [`=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29 "= in the Racket documentation"), and it also has [`<=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29 "<= in the Racket documentation") and [`>=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e~3d%29%29 ">= in the Racket documentation"), for $\le$ and $\ge$.

> **NOTE:**
>
> **Exercise 7** Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `nonzero?`, which returns true when $x \neq 0$, so that `(nonzero? 5)` returns `#t` and `(nonzero? 0)` returns `#f`.

> **NOTE:**
>
> **Exercise 8** Racket’s [`even?`](https://docs.racket-lang.org/reference/number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29 "even? in the Racket documentation") tells you whether an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) is even.
>
> Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `even-and-positive?`, which takes an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $x$ and returns true when $x$ is both even and positive, so that `(even-and-positive? 8)` returns `#t` and `(even-and-positive? -4)` returns `#f`.

> **NOTE:**
>
> **Exercise 9** Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `between-0-and-10?`, which returns true when its [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) $x$ lies in the [closed interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval) $\mathopen{}\left[0, 10\right]\mathclose{}$, so that `(between-0-and-10? 7)` returns `#t` and `(between-0-and-10? 12)` returns `#f`.

### Part 3: lists as data

[Lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) are one of the most important kinds of data in Racket. Try these [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression):

``` racket
(first '(1 2 3))
(rest '(1 2 3))
(cons 0 '(1 2 3))
(list 1 2 3)
(append '(1 2) '(3 4))
```

| [Operation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operation) | What it does |
|----|----|
| [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") | returns the first element of a list that is not empty |
| [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation") | returns the rest of a list that is not empty: every element but the first |
| [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation") | adds one element to the front of a list |
| [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation") | makes a list of its [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) |
| [`append`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._append%29%29 "append in the Racket documentation") | joins lists together |

The quote in `'(1 2 3)` tells Racket that this is a list of data, not an expression to evaluate. Older Racket and Scheme code writes [`car`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._car%29%29 "car in the Racket documentation") for [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") and [`cdr`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cdr%29%29 "cdr in the Racket documentation") for [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"). On lists, they do the same thing.

> **NOTE:**
>
> **Exercise 10** Give the value of each of the five [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in the first code block of Part 3 in comments.

> **NOTE:**
>
> **Exercise 11** Try these three [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression):
>
> ``` racket
> (cons 1 '(2 3))
> (list 1 '(2 3))
> (append '(1) '(2 3))
> ```
>
> Explain in one or two sentences in comments how these three expressions differ.

### Part 4: functions on lists

Here are two examples:

``` racket
(define (first-item L)
  (first L))

(define (second-item L)
  (first (rest L)))
```

so `(first-item '(a b c))` returns `'a` and `(second-item '(a b c))` returns `'b`.

In Exercises [12](#exr-lab1-12) to [15](#exr-lab1-15), use only [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").

> **NOTE:**
>
> **Exercise 12** Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `rest-items`, which returns the rest of a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) that is not empty, so that `(rest-items '(a b c))` returns `'(b c)`.

> **NOTE:**
>
> **Exercise 13** Racket has built-in [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) called [`second`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation") and [`third`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29 "third in the Racket documentation"). Do not use them here, since the point is to build `third-item` from [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") and [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"). You need not handle [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list)s with fewer than three [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element)s.
>
> Define a function `third-item`, which returns the third element of a list with at least three elements, so that `(third-item '(a b c d))` returns `'c`.

> **NOTE:**
>
> **Exercise 14** Use only [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").
>
> Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `add-to-front`, which takes an [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $x$ and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $L$ and returns the list with $x$ added at the front, so that `(add-to-front 'x '(a b c))` returns `'(x a b c)`.

> **NOTE:**
>
> **Exercise 15** Use only [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation"), and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").
>
> Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `make-pair`, which takes two values $x$ and $y$ and returns the two-element [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of $x$ and $y$, so that `(make-pair 'a 'b)` returns `'(a b)`.

### Part 5: putting it together

> **NOTE:**
>
> **Exercise 16** Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `first-is-positive?` that takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers, which you may assume is not empty, and returns true when its first [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) is positive, so that `(first-is-positive? '(3 4 5))` returns `#t` and `(first-is-positive? '(-1 4 5))` returns `#f`.

### Part 6: reflection

Answer Exercises [17](#exr-lab1-17) and [18](#exr-lab1-18) as comments at the end of your `lab1.rkt`.

> **NOTE:**
>
> **Exercise 17** There is no wrong answer here. One or two sentences is enough.
>
> Which Racket feature are you most comfortable with so far?

> **NOTE:**
>
> **Exercise 18** Explain in one or two sentences how a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) can be used to carry out a computation.

## Wrapping up

### Before you submit

Check that your `lab1.rkt`:

- starts with `#lang racket`;
- has your answers to Exercises [1](#exr-lab1-1), [2](#exr-lab1-2), [3](#exr-lab1-3), [10](#exr-lab1-10), and [11](#exr-lab1-11) as comments;
- defines every [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in Exercises [4](#exr-lab1-4) to [9](#exr-lab1-9) and [12](#exr-lab1-12) to [16](#exr-lab1-16);
- passes `lab1-test.rkt`;
- has your reflection answers to Exercises [17](#exr-lab1-17) and [18](#exr-lab1-18) as comments;
- [labels](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) each exercise clearly.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [DrRacket documentation](https://docs.racket-lang.org/drracket/)
- [How to Design Programs](https://htdp.org/)

> **NOTE:**
>
> Adapted from Kameron Decker Harris’s Lab 1 for CSCI 201 at Western Washington University, Fall 2026.

Back to top
