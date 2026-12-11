# Practice Midterm 2

Code

Loop invariants, strong induction, recursion, recurrences and growth rates, with solutions

Published

Last modified: 2026-12-10 18:57:43 (PST)

This practice exam has the length and point total of Midterm 2: 15 exercises worth 48 points, to finish in 50 minutes. It covers the same topics, and its exercises are new ones of the same kinds. It is not graded.

Take it on paper first, in 50 minutes, with only the [Midterm 2 note sheet](../../chapters/note-sheets/midterm-2.llms.md), as you will in the exam. Download the [exercises as a PDF](midterm-2-exercises.pdf), which has no solutions. Then check your answers against the solution after each exercise.

Each solution says what a full-credit answer includes and names the chapter of the notes to review if you missed the exercise.

# Multiple choice

Exercises 1 to 5 are worth 2 points each. Circle one answer for each.

> **NOTE:**
>
> **Exercise 1 (A loop invariant (2 points))**  
>
> ``` text
> procedure f(n)   // n >= 0 is an integer
>     i := 0
>     t := 5
>     while i < n
>         i := i + 1
>         t := t + 2i
>     return t
> ```
>
> Which [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is a [loop invariant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant) of `f`, true at every test of the [guard](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-guard)?
>
> 1.  $t = i(i + 1)$
> 2.  $t = i^2 + 5$
> 3.  $t = i(i + 1) + 5$
> 4.  $t = 2i + 5$

> **NOTE:**
>
> *Solution 1*. (c). At the first test, $i = 0$ and $t = 5 = 0 \cdot 1 + 5$. If $t = i(i + 1) + 5$ at a test, the body makes $i' = i + 1$ and $t' = i(i + 1) + 5 + 2(i + 1) = (i + 1)(i + 2) + 5 = i'(i' + 1) + 5$, so the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is true again at the next test. The other options fail:
>
> - **(a)** It is false at the first test.
> - **(b)** It is false at the second test ($t = 7$ and $i = 1$).
> - **(d)** It is false at the third test ($t = 11$ and $i = 2$).
>
> [Loop Invariants](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html) defines a [loop invariant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant) and shows how to check one.

> **NOTE:**
>
> **Exercise 2 (Base cases for a strong induction (2 points))**  
>
> A [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) has $u_0 = 1$, $u_1 = 1$, $u_2 = 2$, and $u_n = u_{n-1} + u_{n-3}$ for every [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n \ge 3$. A [proof by strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) shows that $u_n \le 2^n$ for every integer $n \ge 0$. Its inductive step proves the bound for $u_n$ from the bounds for $u_{n-1}$ and $u_{n-3}$. Which [base cases](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) does the proof need?
>
> 1.  $n = 0$ only
> 2.  $n = 0$ and $n = 1$
> 3.  $n = 0$, $n = 1$ and $n = 2$
> 4.  $n = 0$, $n = 1$, $n = 2$ and $n = 3$

> **NOTE:**
>
> *Solution 2*. (c). The step for $n$ uses $u_{n-3}$, which exists only when $n - 3 \ge 0$, so the step works only for $n \ge 3$. So $n = 0$, $1$ and $2$ must be [base cases](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), and (a) and (b) leave some of them unproved. In (d), $n = 3$ is not needed as a base case, since the step covers it from $u_2$ and $u_0$.
>
> [Mathematical Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) defines [strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) and explains how many base cases a step needs.

> **NOTE:**
>
> **Exercise 3 (Tracing a recursive function (2 points))**  
>
> ``` racket
> (define (g lst)
>   (cond [(empty? lst) 0]
>         [(even? (first lst)) (+ (first lst) (g (rest lst)))]
>         [else (- (g (rest lst)) 1)]))
> ```
>
> What does `(g '(4 3 6 5 1))` return?
>
> 1.  7
> 2.  10
> 3.  3
> 4.  4

> **NOTE:**
>
> *Solution 3*. (a). Working from the end of the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), `(g '())` is 0, `(g '(1))` is $0 - 1 = -1$, `(g '(5 1))` is $-1 - 1 = -2$, `(g '(6 5 1))` is $6 + (-2) = 4$, `(g '(3 6 5 1))` is $4 - 1 = 3$, and `(g '(4 3 6 5 1))` is $4 + 3 = 7$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) adds the even elements and subtracts 1 for each [odd](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-odd) one. Option (b) adds only the even numbers, and (c) and (d) are the values of two of the inner calls.
>
> [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html) traces [recursive algorithms](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-algorithm) on [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), and [The structure of a recursive function](https://morrison-lab.github.io/ifp/chapters/recursive-functions.html) does the same in Racket.

> **NOTE:**
>
> **Exercise 4 (A recurrence from a function (2 points))**  
>
> Here [`(quotient n 3)`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._quotient%29%29 "quotient in the Racket documentation") is $n / 3$ rounded down.
>
> ``` racket
> (define (digits3 n)
>   (if (< n 3)
>       1
>       (+ 1 (digits3 (quotient n 3)))))
> ```
>
> Let $T(n)$ be the number of calls of `digits3` that the call `(digits3 n)` makes, counting itself. Then $T(n) = 1$ for $n < 3$. For every [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n \ge 3$, which recurrence holds?
>
> 1.  $T(n) = T(n - 1) + 1$
> 2.  $T(n) = T(\mathopen{}\left\lfloor n / 3\right\rfloor\mathclose{}) + 1$
> 3.  $T(n) = 3 T(\mathopen{}\left\lfloor n / 3\right\rfloor\mathclose{}) + 1$
> 4.  $T(n) = T(n - 3) + 1$

> **NOTE:**
>
> *Solution 4*. (b). A call with $n \ge 3$ makes exactly one recursive call, on $\mathopen{}\left\lfloor n / 3\right\rfloor\mathclose{}$, and the $1$ counts the call itself. Option (c) would need three recursive calls, and (a) and (d) shrink the [input](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) by subtracting rather than dividing.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) defines a [recurrence relation](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-recurrence-relation) and counts the calls of recursive [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).

> **NOTE:**
>
> **Exercise 5 (A true big-O statement (2 points))**  
>
> Which [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is true?
>
> 1.  $n^3 = {O\mathopen{}\left(n^2 \log_2 n\right)\mathclose{}}$
> 2.  $3^n = {O\mathopen{}\left(2^n\right)\mathclose{}}$
> 3.  $n! = {O\mathopen{}\left(2^n\right)\mathclose{}}$
> 4.  $\log_2 (n^5) = {O\mathopen{}\left(\log_2 n\right)\mathclose{}}$

> **NOTE:**
>
> *Solution 5*. (d). $\log_2 (n^5) = 5 \log_2 n$, so $c = 5$ and $N = 1$ are [witnesses](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-witness). The others are false:
>
> - **(a)** $\frac{n^3}{n^2 \log_2 n} = \frac{n}{\log_2 n}$ grows without bound.
> - **(b)** $\frac{3^n}{2^n} = (3/2)^n$ grows without bound.
> - **(c)** Going from $n - 1$ to $n$ multiplies $\frac{n!}{2^n}$ by $\frac{n}{2}$, which is at least $\frac{5}{2}$ once $n \ge 5$, so $\frac{n!}{2^n}$ grows without bound.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) defines [big-O](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-big-o) and compares these growth rates.

# Written exercises

Show your work and give reasons for each answer.

> **NOTE:**
>
> **Exercise 6 (A recursive function in Racket (4 points))** The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `(product-of-positives lst)` returns the product of the positive numbers in the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of numbers `lst`, and `1` if there are none. For example, `(product-of-positives '(2 -3 5 0 4))` returns `40`, and `(product-of-positives '(-1 0))` and `(product-of-positives '())` both return `1`. Define `product-of-positives` recursively in Racket.

> **NOTE:**
>
> *Solution 6*.
>
> ``` racket
> (define (product-of-positives lst)
>   (cond [(empty? lst) 1]
>         [(> (first lst) 0)
>          (* (first lst) (product-of-positives (rest lst)))]
>         [else (product-of-positives (rest lst))]))
> ```
>
> An answer written with nested [`if`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29 "if in the Racket documentation")s is equally good.
>
> Full credit needs the [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), which returns `1` for the empty [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), a recursive case that multiplies by the first element only when it is positive, and a recursive call on [`(rest lst)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29 "rest in the Racket documentation") in both recursive cases. Small syntax slips are fine on paper.
>
> [The structure of a recursive function](https://morrison-lab.github.io/ifp/chapters/recursive-functions.html) builds functions like this one from a base case and a recursive case.

> **NOTE:**
>
> **Exercise 7 (When does a recursion stop? (2 points))**  
>
> ``` racket
> (define (evens-down n)
>   (if (= n 0)
>       '()
>       (cons n (evens-down (- n 2)))))
> ```
>
> For example, `(evens-down 6)` returns `'(6 4 2)`. For which [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n \ge 0$ does the call `(evens-down n)` stop? Explain why.

> **NOTE:**
>
> *Solution 7*. It stops exactly when $n$ is even. Each call subtracts 2, so the [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) are $n$, $n - 2$, $n - 4$, and so on, which all have the same parity as $n$. For even $n$ they reach the [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) $0$. For [odd](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-odd) $n$ they go from $1$ to $-1$ and then keep decreasing, so they never equal $0$ and the calls never stop. (Testing [`(<= n 0)`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29 "<= in the Racket documentation") instead of [`(= n 0)`](https://docs.racket-lang.org/reference/generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29 "= in the Racket documentation") would make it stop for every $n$.)
>
> Full credit needs the answer “the even $n$” and the reason that odd arguments skip over the base case.
>
> [Recursion](https://morrison-lab.github.io/mcs/chapters/recursion.html) explains why a [recursive algorithm](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-algorithm) needs each call to move toward its base case.

> **NOTE:**
>
> **Exercise 8 (Proving a loop correct (8 points))**  
>
> ``` text
> procedure powSum(n)   // n >= 0 is an integer
>     i := 0
>     s := 0
>     p := 1
>     while i < n
>         s := s + p
>         p := 2p
>         i := i + 1
>     return s
> ```
>
> Prove that `powSum(n)` returns $2^n - 1$, using the [loop invariant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant) $$s = p - 1 \quad\text{and}\quad p = 2^i \quad\text{and}\quad i \le n.$$ Label your initialization, maintenance and termination steps.

> **NOTE:**
>
> *Solution 8*. Let $I$ be the invariant.
>
> **Initialization.** At the first test, $i = 0$, $s = 0$ and $p = 1$, so $s = 0 = p - 1$, $p = 1 = 2^0$, and $i = 0 \le n$.
>
> **Maintenance.** Suppose $I$ and the [guard](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-guard) $i < n$ are true at a test. At the next test, $s' = s + p$, $p' = 2p$ and $i' = i + 1$, so
>
> $$\begin{aligned}
> s'
> &= s + p
> \\&= (p - 1) + p
> && \text{(} I \text{)}
> \\&= 2p - 1
> \\&= p' - 1,
> \end{aligned}$$
>
> and $p' = 2p = 2 \cdot 2^i = 2^{i + 1} = 2^{i'}$ by $I$. Since $i$ and $n$ are [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) and $i < n$, $i' = i + 1 \le n$.
>
> **Termination.** Each pass raises $i$ by 1, and by $I$, $i \le n$ at every test, so $n - i$ is a nonnegative integer that falls by 1 on each pass, and the loop stops. It stops at a test where $i < n$ is false, so $i \ge n$, and with $i \le n$, $i = n$. Then $p = 2^n$ and $s = 2^n - 1$, which `powSum` returns.
>
> Full credit needs all three steps: initialization checked on the first values, maintenance that uses $I$ and the guard to reach each part of $I$ for the new values, and termination with both why the loop stops and why $i = n$ when it does.
>
> [Loop Invariants](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html) proves loops correct this way, with a [loop invariant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-invariant) and a [loop variant](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#def-loop-variant).

> **NOTE:**
>
> **Exercise 9 (A proof by strong induction (8 points))** A [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) has $c_0 = 2$, $c_1 = 4$, and $$c_n = 4 c_{n-1} - 3 c_{n-2} \quad\text{for every integer } n \ge 2.$$ Prove by [strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) that $c_n = 3^n + 1$ for every [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n \ge 0$. Label your [base cases](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction), inductive hypothesis and inductive step.

> **NOTE:**
>
> *Solution 9*. Let $P(n)$ be the equation $c_n = 3^n + 1$.
>
> **[Base cases](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction).** $c_0 = 2 = 3^0 + 1$ and $c_1 = 4 = 3^1 + 1$. Two are needed, since the recurrence uses the two terms before $c_n$, so it applies only from $n = 2$.
>
> **Inductive hypothesis.** Let $k \ge 1$ be an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers), and suppose $P(m)$ holds for every integer $m$ with $0 \le m$ and $m \le k$.
>
> **Inductive step.** The goal is $c_{k + 1} = 3^{k + 1} + 1$. Since $k + 1 \ge 2$, the recurrence applies, and $k$ and $k - 1$ are both between $0$ and $k$, so
>
> $$\begin{aligned}
> c_{k + 1}
> &= 4 c_k - 3 c_{k - 1}
> && \text{(recurrence)}
> \\&= 4 \mathopen{}\left(3^k + 1\right)\mathclose{} - 3 \mathopen{}\left(3^{k - 1} + 1\right)\mathclose{}
> && \text{(inductive hypothesis)}
> \\&= 4 \cdot 3^k + 4 - 3^k - 3
> \\&= 3 \cdot 3^k + 1
> \\&= 3^{k + 1} + 1.
> \end{aligned}$$
>
> By [strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction), $c_n = 3^n + 1$ for every integer $n \ge 0$.
>
> Full credit needs both base cases, a strong inductive hypothesis that covers every $m$ up to $k$, a step that uses the recurrence and the hypothesis for both $c_k$ and $c_{k-1}$, and correct algebra.
>
> [Mathematical Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) defines [strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) with several base cases.

> **NOTE:**
>
> **Exercise 10 (When a function calls itself twice (2 points))**  
>
> ``` racket
> (define (q n)
>   (cond [(= n 0) 1]
>         [(even? n) (* 2 (q (- n 1)))]
>         [else (+ (q (- n 1)) (q (- n 1)))]))
> ```
>
> For which [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n \ge 1$ does the call `(q n)` call `q` twice directly, rather than once? Explain why.

> **NOTE:**
>
> *Solution 10*. For the [odd](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-odd) $n$. When $n \ge 1$ is even, the second clause makes one call, `(q (- n 1))`, and doubles its value. When $n$ is odd, the [`else`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29 "else in the Racket documentation") clause computes `(q (- n 1))` twice and adds the two values.
>
> Full credit needs “odd $n$” and a reason that points to the two calls in the [`else`](https://docs.racket-lang.org/reference/if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29 "else in the Racket documentation") clause.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) counts the calls of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that call themselves twice.

> **NOTE:**
>
> **Exercise 11 (A recurrence for a call count (2 points))**  
>
> ``` racket
> (define (halves n)
>   (if (<= n 1)
>       1
>       (+ (halves (quotient n 2)) (halves (quotient n 2)))))
> ```
>
> Let $C(n)$ be the number of calls of `halves` that the call `(halves n)` makes, counting itself. Give a [recurrence relation](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-recurrence-relation) for $C(n)$ when $n$ is a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of 2, with its initial term.

> **NOTE:**
>
> *Solution 11*. $C(1) = 1$, and $C(n) = 2 C(n / 2) + 1$ for every [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of 2 with $n \ge 2$. A call with $n \ge 2$ makes two recursive calls, each on $n / 2$, which is again a power of 2, and the $1$ counts the call itself. (For example, $C(2) = 3$ and $C(4) = 7$.)
>
> Full credit needs the initial term $C(1) = 1$ and the recursive rule, 1 point each.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) writes [recurrence relations](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-recurrence-relation) for call counts.

> **NOTE:**
>
> **Exercise 12 (Solving a recurrence by iteration (3 points))** A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `split` makes two recursive calls on $n - 1$ and 3 more steps of its own when $n \ge 1$, and 2 steps when $n = 0$. So its number of steps $T(n)$ has $T(0) = 2$ and $$T(n) = 2 T(n - 1) + 3 \quad\text{for every integer } n \ge 1.$$ Find a [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) for $T(n)$ by [iteration](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-iteration).

> **NOTE:**
>
> *Solution 12*. Iterating,
>
> $$\begin{aligned}
> T(n)
> &= 2 T(n - 1) + 3
> \\&= 4 T(n - 2) + 2 \cdot 3 + 3
> \\&= 8 T(n - 3) + 4 \cdot 3 + 2 \cdot 3 + 3
> \\&= \cdots
> \\&= 2^n T(0) + 3 \mathopen{}\left(2^{n - 1} + \cdots + 2 + 1\right)\mathclose{}
> \\&= 2^n \cdot 2 + 3 \mathopen{}\left(2^n - 1\right)\mathclose{}
> \\&= 5 \cdot 2^n - 3.
> \end{aligned}$$
>
> As a check, $T(1) = 2 \cdot 2 + 3 = 7 = 5 \cdot 2 - 3$.
>
> Full credit needs the pattern after a few substitutions, the general term $2^n T(0)$ plus the geometric sum, and the sum $2^{n - 1} + \cdots + 1 = 2^n - 1$.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) solves recurrences by [iteration](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-iteration).

> **NOTE:**
>
> **Exercise 13 (Checking a closed form (1 point))** A [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) has $S(0) = 1$ and $S(n) = S(n - 1) + 2n + 1$ for every [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $n \ge 1$. Someone claims the [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) $S(n) = (n + 1)^2$. Find $S(4)$ from the recurrence and from the claimed [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression), and say whether the two agree.

> **NOTE:**
>
> *Solution 13*. From the recurrence, $S(1) = 1 + 3 = 4$, $S(2) = 4 + 5 = 9$, $S(3) = 9 + 7 = 16$ and $S(4) = 16 + 9 = 25$. From the [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression), $S(4) = 5^2 = 25$. They agree.
>
> Full credit needs both values and the comparison. One value that agrees is a check, not a proof: proving the formula for every $n$ needs [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction).
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) checks a guessed [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) against the recurrence.

> **NOTE:**
>
> **Exercise 14 (Witnesses for a big-O bound (4 points))** Find [witnesses](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-witness) $c$ and $N$ for $4 n^3 - 5 n + 9 = {O\mathopen{}\left(n^3\right)\mathclose{}}$, and show that they are witnesses.

> **NOTE:**
>
> *Solution 14*. For every $n \ge 1$, $n \le n^3$ and $1 \le n^3$, so
>
> $$\begin{aligned}
> \mathopen{}\left|4 n^3 - 5 n + 9\right|\mathclose{}
> &\le 4 n^3 + 5 n + 9
> && \text{(triangle inequality)}
> \\&\le 4 n^3 + 5 n^3 + 9 n^3
> \\&= 18 n^3.
> \end{aligned}$$
>
> So $c = 18$ and $N = 1$ are [witnesses](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-witness). Other witnesses are fine with a correct argument, such as $c = 4$ and $N = 2$, since $-5 n + 9 < 0$ when $n \ge 2$.
>
> Full credit needs a pair $c$ and $N$ and a chain of [inequalities](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-inequality) that holds for every $n \ge N$.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) defines [big-O](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-big-o) and its [witnesses](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-witness).

> **NOTE:**
>
> **Exercise 15 (A big-O bound that fails (4 points))** Prove that $n \log_2 n = {O\mathopen{}\left(n\right)\mathclose{}}$ is false.

> **NOTE:**
>
> *Solution 15*. Suppose, for a [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that $c > 0$ and $N$ are [witnesses](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-witness), so that $n \log_2 n \le c n$ for every $n \ge N$. Let $n$ be an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) with $n \ge N$, $n \ge 2$ and $n > 2^c$. Then $\log_2 n > c$, and since $n > 0$, $n \log_2 n > c n$, which contradicts $n \log_2 n \le c n$. So no witnesses exist, and $n \log_2 n = {O\mathopen{}\left(n\right)\mathclose{}}$ is false.
>
> Full credit needs a [disproof](https://morrison-lab.github.io/mcs/chapters/iff-existence-disproof.html#def-disproof) that works for every $c$ and $N$: assuming witnesses, choosing $n$ in terms of both $c$ and $N$, the [inequality](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-inequality), and the conclusion. Checking a few values of $c$ is not a disproof.
>
> [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) shows how to disprove a [big-O](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-big-o) bound.

Back to top
