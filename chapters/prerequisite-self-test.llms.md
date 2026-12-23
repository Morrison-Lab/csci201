# Prerequisite Self-Test

Code

Check the background that CSCI 201 assumes, before the course starts

Published

Last modified: 2026-12-22 16:03:24 (PST)

This self-test checks the background that CSCI 201 assumes from its first week: programming from CSCI 141 and 145, and the algebra from your math prerequisite. It is not graded, and nobody sees your answers.

Work each exercise on paper, without notes or a calculator, before you open its solution. To work on paper, download the [exercises as a PDF](prerequisite-self-test-exercises.pdf), which has no solutions.

The whole test takes about 45 minutes. Only your final answers need checking, but work that you can follow helps you find a mistake. Each solution explains the answer and names a page to review if you missed the exercise. The code is in Python. The course itself programs in Racket, which it teaches from the start.

There are 21 exercises: 9 in Programming and 12 in Math. Score yourself by giving one point for each exercise you got right, with no partial credit. Each solution says what a correct answer includes. Your score tells you what to do next:

- If you scored 19 to 21, you are ready.
- If you scored 15 to 18 and got more than half of each part right, read the review pages that the solutions of the exercises you missed name before the first week.
- If you scored 14 or less, or you got at most half of one part right, send me a message through the Canvas inbox in the first week, and we will plan how you can catch up.

The [scoring guide](#sec-prereq-scoring) at the end of this page maps each group of exercises to the material to review.

# Programming

> **NOTE:**
>
> **Exercise 1 (A Boolean expression)** Let `x` hold the value 2.
>
> Is this Python [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) [`True`](https://docs.python.org/3.14/builtins/constants.html#True "True in the Python documentation") or [`False`](https://docs.python.org/3.14/builtins/constants.html#False "False in the Python documentation")?
>
> ``` python
> not (x % 3 == 0) and (x > 4 or x == 2)
> ```

> **NOTE:**
>
> *Solution 1*. The [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) is [`True`](https://docs.python.org/3.14/builtins/constants.html#True "True in the Python documentation"). Here `x % 3` is 2, so `not (x % 3 == 0)` is [`True`](https://docs.python.org/3.14/builtins/constants.html#True "True in the Python documentation"). Also `x == 2` is [`True`](https://docs.python.org/3.14/builtins/constants.html#True "True in the Python documentation"), so `x > 4 or x == 2` is [`True`](https://docs.python.org/3.14/builtins/constants.html#True "True in the Python documentation"). Then `True and True` is [`True`](https://docs.python.org/3.14/builtins/constants.html#True "True in the Python documentation").
>
> The [Propositional Logic](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html) chapter treats [`and`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29 "and in the Racket documentation"), [`or`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29 "or in the Racket documentation") and [`not`](https://docs.racket-lang.org/reference/booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29 "not in the Racket documentation") as [operations](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operation) on truth values, called [logical connectives](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-logical-connective).

> **NOTE:**
>
> **Exercise 2 (Integer division)** In Python, `//` is [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) division.
>
> What is the value of `2027 // 10`?

> **NOTE:**
>
> *Solution 2*. The value is 202. Dividing a nonnegative [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) by 10 with `//` drops its last decimal digit.
>
> For nonnegative integers, `n // d` is the [floor](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-floor) of $n / d$.

> **NOTE:**
>
> **Exercise 3 (A remainder)** In Python, `%` gives the remainder after [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) division.
>
> What is the value of `2027 % 10`?

> **NOTE:**
>
> *Solution 3*. The value is 7. The remainder after dividing a nonnegative [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) by 10 is its last decimal digit, because $2027 = 202 \cdot 10 + 7$.
>
> To review remainders and [divisibility](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-divides), read the definition of [divides](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-divides).

> **NOTE:**
>
> **Exercise 4 (Nested loops)** Consider this Python code:
>
> ``` python
> count = 0
> for i in range(5):
>     for j in range(i, 5):
>         count = count + 1
> ```
>
> What is the value of [`count`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._count%29%29 "count in the Racket documentation") after the code runs?

> **NOTE:**
>
> *Solution 4*. The value is 15. [`range(5)`](https://docs.python.org/3.14/builtins/stdtypes.html#range "range in the Python documentation") gives `i` the values 0, 1, 2, 3 and 4. For each `i`, [`range(i, 5)`](https://docs.python.org/3.14/builtins/stdtypes.html#range "range in the Python documentation") has $5 - i$ values, so the inner loop runs 5, 4, 3, 2 and 1 times. The total is $5 + 4 + 3 + 2 + 1 = 15$.
>
> An answer of 10 or 20 points to the ends of [`range`](https://docs.python.org/3.14/builtins/stdtypes.html#range "range in the Python documentation"): [`range(a, b)`](https://docs.python.org/3.14/builtins/stdtypes.html#range "range in the Python documentation") includes `a` and excludes `b`. Counting loop iterations with a sum like this one starts the chapter [Growth Rates](https://morrison-lab.github.io/mcs/chapters/growth-rates.html).

> **NOTE:**
>
> **Exercise 5 (Tracing a recursive function)** Consider this Python [function](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function):
>
> ``` python
> def p(b, n):
>     if n == 0:
>         return 1
>     return b * p(b, n - 1)
> ```
>
> What does `p(3, 4)` return?

> **NOTE:**
>
> *Solution 5*. `p(3, 4)` returns 81. Each call multiplies by 3 until `p(3, 0)` returns 1:
>
> $$\begin{aligned}
> \operatorname{p}(3, 4)
> &= 3 \cdot \operatorname{p}(3, 3) \\
> &= 3 \cdot 3 \cdot \operatorname{p}(3, 2) \\
> &= 3 \cdot 3 \cdot 3 \cdot \operatorname{p}(3, 1) \\
> &= 3 \cdot 3 \cdot 3 \cdot 3 \cdot \operatorname{p}(3, 0) \\
> &= 3 \cdot 3 \cdot 3 \cdot 3 \cdot 1 \\
> &= 81
> \end{aligned}
> \tag{1}$$
>
> The course writes [functions](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) like this one in Racket, starting in [Functional Programming](https://morrison-lab.github.io/ifp/chapters/functional-programming.html) and continuing in [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html).

> **NOTE:**
>
> **Exercise 6 (The value a recursive function computes)** The Python [function](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) `p` computes a familiar quantity:
>
> ``` python
> def p(b, n):
>     if n == 0:
>         return 1
>     return b * p(b, n - 1)
> ```
>
> In one sentence, what does `p(b, n)` compute for a nonnegative [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) `n`?

> **NOTE:**
>
> *Solution 6*. `p(b, n)` computes $b^n$, the `n`th [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of `b`. Each call multiplies by `b` once, and the calls stop after `n` multiplications, when `n` reaches 0.
>
> To score yourself, count the exercise as correct if your sentence says that the [function](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) raises `b` to the power `n`, or multiplies `b` by itself `n` times. “It multiplies” or “it recurses” is not enough: the sentence must say what quantity comes out.
>
> If this exercise was hard, review recursion from CSCI 145 before the course reaches [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html).

> **NOTE:**
>
> **Exercise 7 (Writing a recursive function)** You may use `xs == []` to test for the empty [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), `xs[0]` for the first element of a list `xs` and `xs[1:]` for the list without its first element.
>
> Write a recursive Python [function](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) `total(xs)` that returns the sum of the numbers in the list `xs`, without a loop or the built-in [`sum`](https://docs.python.org/3.14/builtins/functions.html#sum "sum in the Python documentation").

> **NOTE:**
>
> *Solution 7*.
>
> ``` python
> def total(xs):
>     if xs == []:
>         return 0
>     return xs[0] + total(xs[1:])
> ```
>
> A correct answer has two parts:
>
> - a [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction): the sum of the empty [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) is 0;
> - a recursive case that adds the first element to `total` of the rest of the list.
>
> To score yourself, count the exercise as correct if both parts are there and the recursive call is on a shorter list. If the base case is missing, or the [function](https://morrison-lab.github.io/ifp/chapters/writing-functions.html#def-program-function) calls itself on the whole list, the function never stops, so count the exercise as missed. If only a detail is wrong, such as `xs[1]` where `xs[1:]` was meant, count it as correct and fix the detail.
>
> Pseudocode or another language is fine, as long as the base case and the recursive call are clear. In Racket, [`first`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29 "first in the Racket documentation") and [`rest`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation") play the parts of `xs[0]` and `xs[1:]` (see [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html)).

> **NOTE:**
>
> **Exercise 8 (A stack)** Start with an empty [stack](https://morrison-lab.github.io/dsc/chapters/expression-trees.html#def-stack) and perform these operations in order:
>
> push 5, push 8, push 2, pop, push 7, pop, pop.
>
> Which values do the three pops return, in order?

> **NOTE:**
>
> *Solution 8*. The pops return 2, 7 and 8, in that order. A [stack](https://morrison-lab.github.io/dsc/chapters/expression-trees.html#def-stack) is last in, first out: each pop removes the last value pushed that is still on the stack. After the three pops, the stack holds only 5.
>
> To score yourself, count the exercise as correct only if all three values are right and in order. To review, reread your CSCI 145 notes on stacks and [queues](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue).
>
> The course uses stacks to explain how recursive calls run.

> **NOTE:**
>
> **Exercise 9 (A queue)** Start with an empty [queue](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue) and perform these operations in order, where “add” puts a value at the back and “remove” takes the value at the front:
>
> add 5, add 8, add 2, remove, add 7, remove, remove.
>
> Which values do the three removes return, in order?

> **NOTE:**
>
> *Solution 9*. The removes return 5, 8 and 2, in that order. A [queue](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue) is first in, first out: each remove takes the value that has waited longest. After the three removes, the queue holds only 7.
>
> The course uses queues for [breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-bfs) on [Graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html).

# Math

> **NOTE:**
>
> **Exercise 10 (Multiplying powers)** Write $8^3 \cdot 2^4$ as a single [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of 2, such as $2^7$.

> **NOTE:**
>
> *Solution 10*. The product is $2^{13}$. Since $8 = 2^3$, $8^3 = 2^9$ by the rule for [a power of a power](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-double-exp). Then $2^9 \cdot 2^4 = 2^{9 + 4}$ by the rule for [a power of a sum](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-power-sum).
>
> To review powers, read the definition of [an exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent).

> **NOTE:**
>
> **Exercise 11 (Doubling a power)** Let $n$ be an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers).
>
> Write $2^n + 2^n$ as a single [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of 2.

> **NOTE:**
>
> *Solution 11*. The sum is $2^{n+1}$, because $2^n + 2^n = 2 \cdot 2^n = 2^{n+1}$.
>
> Steps like this one come up in many [Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof). To review adding [exponents](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent), read the rule for [a power of a sum](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-power-sum).

> **NOTE:**
>
> **Exercise 12 (A logarithm)** Evaluate $\log_2 \mathopen{}\left(8^5\right)\mathclose{}$ without a calculator.

> **NOTE:**
>
> *Solution 12*. The value is 15. Since $8 = 2^3$, $8^5 = \mathopen{}\left(2^3\right)\mathclose{}^5 = 2^{15}$, and the [logarithm](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm) to the [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2 of $2^{15}$ is 15.
>
> To review logarithms, read the definition of [a logarithm](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm) and the rule for [a logarithm of a power](https://morrison-lab.github.io/mds/algebra-exponentials.html#thm-log-exp).

> **NOTE:**
>
> **Exercise 13 (Rounding a logarithm down)** For a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$, the [floor](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-floor) $\mathopen{}\left\lfloor x\right\rfloor\mathclose{}$ is the largest [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) that is at most $x$.
>
> Find $\mathopen{}\left\lfloor\log_2 100\right\rfloor\mathclose{}$ without a calculator.

> **NOTE:**
>
> *Solution 13*. The value is 6. Since $2^6 = 64 \le 100 < 128 = 2^7$, $\log_2 100$ is between 6 and 7.
>
> The value is also the number of times that 100 can be halved before reaching 1, rounding down each time: 100, 50, 25, 12, 6, 3, 1. That count is why [logarithms](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm) come up so often in [computer science](https://morrison-lab.github.io/mcs/#def-computer-science), for example as the number of steps of binary search. To review, read the definitions of [a logarithm](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm) and [the floor](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-floor).

> **NOTE:**
>
> **Exercise 14 (Composing two functions)** Let $f(x) = 3x - 1$ and $g(x) = x^2$.
>
> Find $f(g(2))$.

> **NOTE:**
>
> *Solution 14*. The value is 11. First, $g(2) = 4$, so $f(g(2)) = f(4) = 3 \cdot 4 - 1 = 11$.
>
> The course writes $f(g(x))$ as $(f \circ g)(x)$ and uses [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) throughout. To review, read the definition of [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition).

> **NOTE:**
>
> **Exercise 15 (Composing in the other order)** Let $f(x) = 3x - 1$ and $g(x) = x^2$.
>
> Find $g(f(2))$.

> **NOTE:**
>
> *Solution 15*. The value is 25. First, $f(2) = 5$, so $g(f(2)) = g(5) = 25$. Composing in the other order gives $f(g(2)) = 11$ instead, so the order of a [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) matters.
>
> To review, read the definition of [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition).

> **NOTE:**
>
> **Exercise 16 (Evaluating a sum)** Evaluate $\sum_{i=0}^{4} 2^i$.

> **NOTE:**
>
> *Solution 16*. The sum is 31. The terms for $i = 0, 1, 2, 3, 4$ are $1, 2, 4, 8, 16$, and their sum is 31. The index starts at 0, so the sum has five terms.
>
> To review, read the definition of [summation notation](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).

> **NOTE:**
>
> **Exercise 17 (Writing a sum)** Write $3 + 6 + 9 + \cdots + 30$ in [summation notation](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).

> **NOTE:**
>
> *Solution 17*. One answer is $\sum_{k=1}^{10} 3k$. Other correct forms are fine, such as $\sum_{k=0}^{9} 3(k + 1)$ or $3 \sum_{k=1}^{10} k$.
>
> To score yourself, check that the index runs over 10 values and that the summand gives 3, 6, and so on up to 30 at those values. Count the exercise as correct only if both hold.
>
> To review, read the definition of [summation notation](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).

> **NOTE:**
>
> **Exercise 18 (Expanding a square)** Let $n$ be an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers).
>
> Simplify $(n + 1)^2 - n^2$.

> **NOTE:**
>
> *Solution 18*. The [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) simplifies to $2n + 1$, because $(n + 1)^2 = n^2 + 2n + 1$.
>
> Steps like this one make up most of the algebra in [Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof). To review algebra, see the free textbook Abramson et al. ([2021](#ref-abramson2021algebra)).

> **NOTE:**
>
> **Exercise 19 (Adding to a fraction)** Let $n$ be an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers).
>
> Write $\dfrac{n(n + 1)}{2} + (n + 1)$ as one fraction whose numerator is factored.

> **NOTE:**
>
> *Solution 19*. The sum is $\dfrac{(n + 1)(n + 2)}{2}$. Write $n + 1$ as $\dfrac{2(n + 1)}{2}$, add the two fractions, and factor out $n + 1$:
>
> $$\frac{n(n + 1) + 2(n + 1)}{2} = \frac{(n + 1)(n + 2)}{2}.$$
>
> This step appears in the [Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) chapter. To review algebra, see the free textbook Abramson et al. ([2021](#ref-abramson2021algebra)).

> **NOTE:**
>
> **Exercise 20 (Solving an inequality)** For which [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n$ is $3n - 7 > n + 5$?

> **NOTE:**
>
> *Solution 20*. The [inequality](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-inequality) holds for every [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n > 6$, that is, for $n \ge 7$. Subtracting $n$ from both sides and adding 7 gives $2n > 12$, and dividing both sides by 2 gives $n > 6$.
>
> To review, read the rule for [multiplying both sides of an inequality by a positive number](https://morrison-lab.github.io/mds/algebra-basics.html#thm-mult-ineq).

> **NOTE:**
>
> **Exercise 21 (Negating an inequality)** True or false: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $a$ and $b$, if $a < b$ then $-a < -b$.

> **NOTE:**
>
> *Solution 21*. The [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is false. Multiplying both sides of an [inequality](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-inequality) by a negative number reverses it, so $a < b$ gives $-a > -b$. For example, $1 < 2$, but $-1 > -2$.
>
> To review, read the rule for [negating both sides of an inequality](https://morrison-lab.github.io/mds/algebra-basics.html#thm-neg-ineq).

# Scoring guide

The table groups the exercises by topic. If you missed most of a group, start with the material listed for it. The cutoffs on this page are rules of thumb for planning your review, not a grade.

| Group | Exercise numbers | Where to review |
|:---|:---|:---|
| Boolean [expressions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-expression), [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) division and remainders | 1 to 3 | [Propositional logic](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html), [the floor](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-floor), [divisibility](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-divides); CSCI 141 or 145 notes on loops and [operators](https://morrison-lab.github.io/mcs/chapters/functions.html#def-operator) |
| Loops and counting | 4 | [Growth rates](https://morrison-lab.github.io/mcs/chapters/growth-rates.html) |
| Recursion | 5 to 7 | [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html), [Functional programming](https://morrison-lab.github.io/ifp/chapters/functional-programming.html) |
| [Stacks](https://morrison-lab.github.io/dsc/chapters/expression-trees.html#def-stack) and [queues](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue) | 8 and 9 | CSCI 145 notes; [Graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html) for queues |
| [Exponents](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) and [logarithms](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm) | 10 to 13 | [Exponentials](https://morrison-lab.github.io/mds/algebra-exponentials.html), [logarithms](https://morrison-lab.github.io/mcs/chapters/growth-rates.html#def-logarithm) |
| [Function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) | 14 and 15 | [Functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) |
| [Summation notation](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) | 16 and 17 | [Summation notation](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) |
| Algebra and [inequalities](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-inequality) | 18 to 21 | [Basic algebra](https://morrison-lab.github.io/mds/algebra-basics.html), [Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) for the algebra it uses |

If you are unsure whether you are ready for the course, the exercises you missed matter more than the total: a miss in recursion (exercises 5 to 7) or in exponents, logarithms and composition (exercises 10 to 15) is the one to fix first, because the first weeks build on them.

# References

Abramson, Jay et al. 2021. *Algebra and Trigonometry*. 2nd ed. OpenStax. <https://openstax.org/books/algebra-and-trigonometry-2e/pages/preface>.

Back to top
