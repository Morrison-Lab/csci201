# Practice Midterm 1

Code

Logic, integers, sets and induction, with solutions

Published

Last modified: 2026-12-28 08:39:28 (PST)

This practice exam has the length and point total of Midterm 1: 15 exercises worth 52 points, to finish in 50 minutes. It covers the same topics, and its exercises are new ones of the same kinds. It is not graded.

Take it on paper first, in 50 minutes, with only the [Midterm 1 note sheet](../../chapters/note-sheets/midterm-1.llms.md), as you will in the exam. Download the [exercises as a PDF](midterm-1-exercises.pdf), which has no solutions. Then check your answers against the solution after each exercise.

Each solution says what a full-credit answer includes and names the chapter of the notes to review if you missed the exercise.

# Multiple choice

Exercises 1 to 5 are worth 2 points each. Circle one answer for each.

> **NOTE:**
>
> **Exercise 1 (Negating a nested quantifier (2 points))**  
>
> Which [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is the [negation](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-not) of “for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n$, there is an integer $m$ such that $m + n = 0$”?
>
> 1.  For every integer $n$, there is an integer $m$ such that $m + n \neq 0$.
> 2.  There is an integer $n$ and an integer $m$ such that $m + n \neq 0$.
> 3.  There is an integer $n$ such that for every integer $m$, $m + n \neq 0$.
> 4.  For every integer $n$ and every integer $m$, $m + n \neq 0$.

> **NOTE:**
>
> *Solution 1*. (c). Negating a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) flips each [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) and negates the [predicate](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate), so $\forall n \in \mathbb{Z}, \exists m \in \mathbb{Z}, m + n = 0$ becomes $\exists n \in \mathbb{Z}, \forall m \in \mathbb{Z}, m + n \neq 0$. Option (a) flips no quantifier, and options (b) and (d) flip only one.
>
> [Equivalence and Negation](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html) works through negating quantified statements.

> **NOTE:**
>
> **Exercise 2 (The converse of a conditional (2 points))**  
>
> Which [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) of “if a triangle is equilateral, then it is isosceles”?
>
> 1.  If a triangle is isosceles, then it is equilateral.
> 2.  If a triangle is not equilateral, then it is not isosceles.
> 3.  If a triangle is not isosceles, then it is not equilateral.
> 4.  A triangle is equilateral and is not isosceles.

> **NOTE:**
>
> *Solution 2*. (a). The [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) of $P \Rightarrow Q$ is $Q \Rightarrow P$. Option (b) is the [inverse](https://en.wikipedia.org/wiki/Inverse_(logic)), option (c) is the [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive), and option (d) is the [negation](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-not).
>
> [Propositional Logic](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html) defines the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse), and [Contrapositive and Contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html) the [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive).

> **NOTE:**
>
> **Exercise 3 (Membership and subsets (2 points))**  
>
> Let $A = {\mathopen{}\left\{3, {\mathopen{}\left\{4, 5\right\}\mathclose{}}, \emptyset\right\}\mathclose{}}$. Which [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is true?
>
> 1.  $4 \in A$
> 2.  ${\mathopen{}\left\{3\right\}\mathclose{}} \in A$
> 3.  ${\mathopen{}\left\{4, 5\right\}\mathclose{}} \subseteq A$
> 4.  ${\mathopen{}\left\{\emptyset, 3\right\}\mathclose{}} \subseteq A$

> **NOTE:**
>
> *Solution 3*. (d). The [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $A$ are $3$, ${\mathopen{}\left\{4, 5\right\}\mathclose{}}$ and $\emptyset$. Both $\emptyset$ and $3$ are elements of $A$, so ${\mathopen{}\left\{\emptyset, 3\right\}\mathclose{}} \subseteq A$. Option (a) is false because $4$ is an element of the element ${\mathopen{}\left\{4, 5\right\}\mathclose{}}$, not of $A$. Option (b) is false because ${\mathopen{}\left\{3\right\}\mathclose{}}$ is not one of the three elements. Option (c) is false because $4 \notin A$.
>
> [Sets](https://morrison-lab.github.io/mcs/chapters/sets.html) separates membership from [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset).

> **NOTE:**
>
> **Exercise 4 (Divisibility (2 points))**  
>
> Which [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is true?
>
> 1.  $3 \mid 10$
> 2.  $0 \mid 6$
> 3.  $-4 \mid 12$
> 4.  $12 \mid 4$

> **NOTE:**
>
> *Solution 4*. (c). $-4 \mid 12$ because $12 = (-4)(-3)$ and $-3$ is an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers). No integer $k$ gives $10 = 3k$, $6 = 0k$ or $4 = 12k$, so the other three are false.
>
> [Divisibility](https://morrison-lab.github.io/mcs/chapters/divisibility.html) defines [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides).

> **NOTE:**
>
> **Exercise 5 (Setting up an inductive step (2 points))**  
>
> A [proof by induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) shows that $2^n > n + 1$ for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n \ge 2$. Which is the inductive step?
>
> 1.  Assume that $2^n > n + 1$ for every integer $n \ge 2$, and show that $2^{k + 1} > k + 2$.
> 2.  Assume that $2^k > k + 1$ for some integer $k \ge 2$, and show that $2^{k + 1} > k + 2$.
> 3.  Assume that $2^{k + 1} > k + 2$ for some integer $k \ge 2$, and show that $2^k > k + 1$.
> 4.  Show that $2^2 > 2 + 1$.

> **NOTE:**
>
> *Solution 5*. (b). The inductive step assumes the claim for one [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $k$ and shows it for $k + 1$. Option (a) assumes what the proof sets out to show, option (c) runs the step backwards, and option (d) is the [base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction).
>
> [Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) sets out the parts of a [proof by induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction).

# Written exercises

Show your work and give reasons for each answer.

> **NOTE:**
>
> **Exercise 6 (A truth table (4 points))** Construct a [truth table](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-truth-table) for $P \Rightarrow (Q \land R)$ and $(P \Rightarrow Q) \land R$, with a column for each of $Q \land R$ and $P \Rightarrow Q$.

> **NOTE:**
>
> *Solution 6*.
>
> | $P$ | $Q$ | $R$ | $Q \land R$ | $P \Rightarrow (Q \land R)$ | $P \Rightarrow Q$ | $(P \Rightarrow Q) \land R$ |
> |:--:|:--:|:--:|:--:|:--:|:--:|:--:|
> | T | T | T | T | T | T | T |
> | T | T | F | F | F | T | F |
> | T | F | T | F | F | F | F |
> | T | F | F | F | F | F | F |
> | F | T | T | T | T | T | T |
> | F | T | F | F | T | T | F |
> | F | F | T | F | T | T | T |
> | F | F | F | F | T | T | F |
>
> Full credit needs all eight rows right. A [conditional](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication) with a false hypothesis is true, which decides the last four rows of both $P \Rightarrow$ columns.
>
> [Propositional Logic](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html) gives the [truth table](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-truth-table) of each connective.

> **NOTE:**
>
> **Exercise 7 (Equivalent or not (2 points))** Use your table from [Exercise 6](#exr-pm1-truth-table) to decide whether $P \Rightarrow (Q \land R)$ and $(P \Rightarrow Q) \land R$ are [logically equivalent](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#def-logically-equivalent). Give a reason.

> **NOTE:**
>
> *Solution 7*. They are not [logically equivalent](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#def-logically-equivalent). In the row where $P$, $Q$ and $R$ are all false, $P \Rightarrow (Q \land R)$ is true and $(P \Rightarrow Q) \land R$ is false. One row where the two columns differ is enough.
>
> [Equivalence and Negation](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html) defines [logical equivalence](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#def-logically-equivalent).

> **NOTE:**
>
> **Exercise 8 (Writing a statement in symbols (2 points))** Write this [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) in symbols, with [quantifiers](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier): “there is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) whose square is greater than every real number.”

> **NOTE:**
>
> *Solution 8*. $\exists x \in \mathbb{R}, \forall y \in \mathbb{R}, x^2 > y$. The order matters: one number $x$ must work for every $y$, so $\exists x$ comes first.
>
> [Predicates and Quantifiers](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html) covers nested quantifiers.

> **NOTE:**
>
> **Exercise 9 (Negating the statement in symbols (2 points))** Give the [negation](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-not) of the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) in [Exercise 8](#exr-pm1-quantifier-symbols) in symbols, with no $\neg$ in front of a [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier).

> **NOTE:**
>
> *Solution 9*. $\forall x \in \mathbb{R}, \exists y \in \mathbb{R}, x^2 \le y$. Each [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) flips, and $\neg (x^2 > y)$ is $x^2 \le y$.
>
> [Equivalence and Negation](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html) works through negating quantified [statements](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition).

> **NOTE:**
>
> **Exercise 10 (True or false (2 points))** Is the [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) in [Exercise 8](#exr-pm1-quantifier-symbols) true or false? Give a reason.

> **NOTE:**
>
> *Solution 10*. It is false, because its [negation](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-not) is true. Given any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$, take $y = x^2$. Then $y$ is a real number and $x^2 \le y$.
>
> [Predicates and Quantifiers](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html) shows how to show a “for every” [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) true.

> **NOTE:**
>
> **Exercise 11 (The contrapositive (2 points))** Give the [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive) of this [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition): “for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n$, if $n^3 + 5$ is [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd), then $n$ is even.”

> **NOTE:**
>
> *Solution 11*.
>
> For every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n$, if $n$ is [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd), then $n^3 + 5$ is even. The [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive) of $P \Rightarrow Q$ is $\neg Q \Rightarrow \neg P$, and an integer that is not even is odd. The [quantifier](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-quantifier) “for every integer $n$” stays as it is.
>
> [Contrapositive and Contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html) defines the contrapositive.

> **NOTE:**
>
> **Exercise 12 (A proof by contrapositive (6 points))** Prove that for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n$, if $n^3 + 5$ is [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd), then $n$ is even, by proving its [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive) from [Exercise 11](#exr-pm1-contrapositive-statement).

> **NOTE:**
>
> *Solution 12*.
>
> We prove the [contrapositive](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-contrapositive): for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n$, if $n$ is [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd), then $n^3 + 5$ is even.
>
> Let $n$ be an [odd integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd). Then $n = 2k + 1$ for some integer $k$. So
>
> $$\begin{aligned}
> n^3 + 5
> &= (2k + 1)^3 + 5
> \\&= 8k^3 + 12k^2 + 6k + 1 + 5
> \\&= 8k^3 + 12k^2 + 6k + 6
> \\&= 2(4k^3 + 6k^2 + 3k + 3).
> \end{aligned}$$
>
> Here $4k^3 + 6k^2 + 3k + 3$ is an integer, because sums and products of integers are integers. So $n^3 + 5$ is even. The contrapositive is true, so the original [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is true.
>
> Full credit needs the odd form of $n$, the expansion, the factor of 2 with an integer cofactor, and the closing sentence that ties the contrapositive to the original statement.
>
> [Contrapositive and Contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html) works examples like this one.

> **NOTE:**
>
> **Exercise 13 (A proof by contradiction (6 points))** Prove by [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction) that there are no [integers](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $x$ and $y$ such that $10x + 15y = 4$.

> **NOTE:**
>
> *Solution 13*. Suppose, for a [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that there are [integers](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $x$ and $y$ with $10x + 15y = 4$. Then $5(2x + 3y) = 4$, so $2x + 3y = \frac{4}{5}$. But $2x + 3y$ is an integer, because sums and products of integers are integers, while $\frac{4}{5}$ lies strictly between the consecutive integers $0$ and $1$, so it is not an integer. This is a contradiction, so no such integers $x$ and $y$ exist.
>
> Full credit needs a supposition that states the existence of such $x$ and $y$, the factor of 5, a reason that $2x + 3y$ is an integer, and the contradiction.
>
> [Contrapositive and Contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html) sets out [proof by contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction).

> **NOTE:**
>
> **Exercise 14 (A set identity (8 points))** Prove that [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$, $B$ and $C$, $(A \cup B) \setminus C = (A \setminus C) \cup (B \setminus C)$.

> **NOTE:**
>
> *Solution 14*. We show that each side is a [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of the other.
>
> ($\subseteq$) Let $x \in (A \cup B) \setminus C$. Then $x \in A \cup B$ and $x \notin C$. If $x \in A$, then $x \in A \setminus C$, since $x \notin C$. If $x \in B$, then $x \in B \setminus C$, for the same reason. In either case $x \in (A \setminus C) \cup (B \setminus C)$.
>
> ($\supseteq$) Let $x \in (A \setminus C) \cup (B \setminus C)$. If $x \in A \setminus C$, then $x \in A$ and $x \notin C$. If $x \in B \setminus C$, then $x \in B$ and $x \notin C$. In either case $x \in A \cup B$ and $x \notin C$, so $x \in (A \cup B) \setminus C$.
>
> Each side is a subset of the other, so the two [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) are equal.
>
> Full credit needs both inclusions, each with the two cases.
>
> [Set Proofs](https://morrison-lab.github.io/mcs/chapters/set-proofs.html) works proofs of set identities by [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) chasing.

> **NOTE:**
>
> **Exercise 15 (A proof by induction (8 points))** Prove by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) that for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $n \ge 1$, $$\sum_{i=1}^{n} (4i - 3) = n(2n - 1).$$

> **NOTE:**
>
> *Solution 15*.
>
> [Base case](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) ($n = 1$): the left side is $4 \cdot 1 - 3 = 1$, and the right side is $1 \cdot (2 \cdot 1 - 1) = 1$.
>
> Inductive step: suppose that $\sum_{i=1}^{k} (4i - 3) = k(2k - 1)$ for some [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $k \ge 1$. Then
>
> $$\begin{aligned}
> \sum_{i=1}^{k + 1} (4i - 3)
> &= \sum_{i=1}^{k} (4i - 3) + \mathopen{}\left(4(k + 1) - 3\right)\mathclose{}
> \\&= k(2k - 1) + 4k + 1
> \\&= 2k^2 - k + 4k + 1
> \\&= 2k^2 + 3k + 1
> \\&= (k + 1)(2k + 1)
> \\&= (k + 1)\mathopen{}\left(2(k + 1) - 1\right)\mathclose{}.
> \end{aligned}$$
>
> The second line uses the inductive hypothesis. So the claim holds for $k + 1$, and by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) it holds for every integer $n \ge 1$.
>
> Full credit needs the base case, an inductive hypothesis for one integer $k$, the place where the hypothesis is used, and algebra that reaches $(k + 1)\mathopen{}\left(2(k + 1) - 1\right)\mathclose{}$.
>
> [Induction](https://morrison-lab.github.io/mcs/chapters/induction.html) works more sums like this one.

Back to top
