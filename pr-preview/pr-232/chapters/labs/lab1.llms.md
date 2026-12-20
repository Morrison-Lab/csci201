# Lab 1

Code

Racket basics and functions

Published

Last modified: 2026-12-19 20:57:20 (PST)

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

Put your name on its `Name:` line. Write your written answers and reflections as comments in that file, under its label for each task, such as `;; Task 1`. The examples on this page that are not tasks, such as `above-zero?`, are for trying out. You need not copy them into your file. A comment in Racket starts with a semicolon and runs to the end of the line.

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

## Tasks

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

#### Task 1

In comments in your `lab1.rkt`, write the value of each [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) above, for example `;; (+ 3 5) is 8`.

#### Task 2

Try this [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression), which is not correct:

``` racket
(10 + 20)
```

In one or two sentences in comments, explain why it gives an error.

#### Task 3

Try this [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression), which is not correct either:

``` racket
(+ (10) 20)
```

In one or two sentences in comments, explain why it gives an error.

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

#### Task 4

Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `square`, which returns $x^2$.

For example:

``` racket
(square 5)     ; returns 25
```

#### Task 5

Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `triple`, which returns $3x$.

For example:

``` racket
(triple 4)     ; returns 12
```

#### Task 6

Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `average`, which takes two numbers $x$ and $y$ and returns their average.

For example:

``` racket
(average 4 10) ; returns 7
```

### Part 2: conditionals and predicates

Racket writes true as `#t` and false as `#f`. A Racket [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that returns `#t` or `#f` can express a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate). By custom, the name of such a function ends in a question mark.

For example, the predicate $P(x)$: “$x > 0$” becomes this Racket function:

``` racket
(define (above-zero? x)
  (> x 0))
```

Try `(above-zero? 5)`, `(above-zero? -2)` and `(above-zero? 0)`.

Racket combines true-or-false values with [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation") and [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation"), as logic combines [statements](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) with $\land$, $\lor$ and $\lnot$: for example, [`(and (> x 0) (< x 5))`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation") is true exactly when $0 < x < 5$. Racket writes $=$ as [`=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29 "= in the Racket documentation"), and it also has [`<=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29 "<= in the Racket documentation") and [`>=`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e~3d%29%29 ">= in the Racket documentation"), for $\le$ and $\ge$.

#### Task 7

Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `nonzero?`, which returns true when $x \neq 0$.

For example:

``` racket
(nonzero? 5)             ; returns #t
(nonzero? 0)             ; returns #f
```

#### Task 8

Racket’s [`even?`](https://docs.racket-lang.org/reference/number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29 "even? in the Racket documentation") tells you whether an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) is even.

Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `even-and-positive?`, which takes an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $x$ and returns true when $x$ is both even and positive.

For example:

``` racket
(even-and-positive? 8)   ; returns #t
(even-and-positive? -4)  ; returns #f
```

#### Task 9

Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `between-0-and-10?`, which returns true when $0 \le x \le 10$.

For example:

``` racket
(between-0-and-10? 7)    ; returns #t
(between-0-and-10? 12)   ; returns #f
```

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

#### Task 10

In comments, write the value of each of the five [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) in the first code block of Part 3.

#### Task 11

Try these three [expressions](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression):

``` racket
(cons 1 '(2 3))
(list 1 '(2 3))
(append '(1) '(2 3))
```

In one or two sentences in comments, explain how these three expressions differ.

### Part 4: functions on lists

Here are two examples:

``` racket
(define (first-item L)
  (first L))

(define (second-item L)
  (first (rest L)))
```

so `(first-item '(a b c))` returns `'a` and `(second-item '(a b c))` returns `'b`.

In Tasks 12 to 15, use only [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation") and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").

#### Task 12

Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `rest-items`, which returns the rest of a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) that is not empty.

For example:

``` racket
(rest-items '(a b c))       ; returns '(b c)
```

#### Task 13

Racket has built-in [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) called [`second`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29 "second in the Racket documentation") and [`third`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29 "third in the Racket documentation"). Do not use them here, since the point is to build `third-item` from [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") and [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation").

Define a function `third-item`, which returns the third element of a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with at least three elements. You need not handle shorter lists.

For example:

``` racket
(third-item '(a b c d))     ; returns 'c
```

#### Task 14

Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `add-to-front`, which takes an element $x$ and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $L$ and returns the list with $x$ added at the front. Use only [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation") and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").

For example:

``` racket
(add-to-front 'x '(a b c))  ; returns '(x a b c)
```

#### Task 15

Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `make-pair`, which takes two values $x$ and $y$ and returns the two-element [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of $x$ and $y$. Use only [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation"), [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation"), [`cons`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29 "cons in the Racket documentation") and [`list`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").

For example:

``` racket
(make-pair 'a 'b)           ; returns '(a b)
```

### Part 5, Task 16: putting it together

Define a [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) `first-is-positive?` that takes a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers, which you may assume is not empty, and returns true when its first element is positive.

For example:

``` racket
(first-is-positive? '(3 4 5))   ; returns #t
(first-is-positive? '(-1 4 5))  ; returns #f
```

### Part 6: reflection

Answer Tasks 17 and 18 as comments at the end of your `lab1.rkt`.

#### Task 17

Which Racket feature are you most comfortable with so far? There is no wrong answer. One or two sentences is enough.

#### Task 18

In one or two sentences, explain how a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) can be used to carry out a computation.

## Wrapping up

### Before you submit

Check that your `lab1.rkt`:

- starts with `#lang racket`;
- has your answers to Tasks 1, 2, 3, 10 and 11 as comments;
- defines every [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in Tasks 4 to 9 and 12 to 16;
- passes `lab1-test.rkt`;
- has your reflection answers to Tasks 17 and 18 as comments;
- [labels](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) each task clearly.

### Resources

- [Racket documentation](https://docs.racket-lang.org)
- [DrRacket documentation](https://docs.racket-lang.org/drracket/)
- [How to Design Programs](https://htdp.org/)

> **NOTE:**
>
> Adapted from Kameron Decker Harris’s Lab 1 for CSCI 201 at Western Washington University, Fall 2026.

Back to top
