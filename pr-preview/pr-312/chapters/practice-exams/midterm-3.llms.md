# Practice Midterm 3

Code

Relations and functions, graphs, finite automata and trees, with solutions

Published

Last modified: 2026-12-26 10:57:38 (PST)

This practice exam has the length and point total of Midterm 3: 23 exercises worth 52 points, to finish in 50 minutes. It covers the same topics, and its exercises are new ones of the same kinds. It is not graded.

Take it on paper first, in 50 minutes, with only the [Midterm 3 note sheet](../../chapters/note-sheets/midterm-3.llms.md), as you will in the exam. Download the [exercises as a PDF](midterm-3-exercises.pdf), which has no solutions. Then check your answers against the solution after each exercise.

Each solution says what a full-credit answer includes and names the chapter of the notes to review if you missed the exercise.

# Multiple choice

Exercises 1 to 6 are worth 2 points each. Circle one answer for each.

> **NOTE:**
>
> **Exercise 1 (Symmetric but not transitive (2 points))**  
>
> Which [relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-binary-relation) $R$ on the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $\mathbb{Z}$ of [integers](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) is [symmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-symmetric-relation) but not [transitive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-transitive)?
>
> 1.  $a \mathrel{R} b$ if $a \le b$
> 2.  $a \mathrel{R} b$ if $a + b$ is [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd)
> 3.  $a \mathrel{R} b$ if $a - b$ is even
> 4.  $a \mathrel{R} b$ if $a$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) $b$

> **NOTE:**
>
> *Solution 1*. (b). It is [symmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-symmetric-relation), since $a + b = b + a$. It is not [transitive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-transitive): $0 + 1$ and $1 + 2$ are [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd), but $0 + 2$ is even, so $0 \mathrel{R} 1$ and $1 \mathrel{R} 2$ but not $0 \mathrel{R} 2$. The other options fail:
>
> - **(a)** It is transitive but not symmetric: $1 \le 2$ but $2 \not\le 1$.
> - **(c)** It is symmetric and transitive (it is an [equivalence relation](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-relation)).
> - **(d)** It is transitive but not symmetric: $1$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) $2$, but $2$ does not divide $1$.
>
> [Properties of Relations](https://morrison-lab.github.io/dsc/chapters/relation-properties.html) defines each property, with examples of relations that have some and not others.

> **NOTE:**
>
> **Exercise 2 (A bijection (2 points))**  
>
> Which [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f : \mathbb{Z}\to \mathbb{Z}$ is [bijective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-bijective)?
>
> 1.  $f(n) = 2 n$
> 2.  $f(n) = n^2$
> 3.  $f(n) = 7 - n$
> 4.  $f(n) = \mathopen{}\left|n\right|\mathclose{} + 1$

> **NOTE:**
>
> *Solution 2*. (c). It is [injective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-injective): $7 - n = 7 - m$ gives $n = m$. It is [surjective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-surjective): for any [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $k$, $f(7 - k) = 7 - (7 - k) = k$. The other options fail:
>
> - **(a)** It is injective but not surjective: no integer $n$ has $2 n = 1$.
> - **(b)** It is neither: $f(1) = f(-1)$, and no integer $n$ has $n^2 = -1$.
> - **(d)** It is neither: $f(1) = f(-1)$, and no integer $n$ has $\mathopen{}\left|n\right|\mathclose{} + 1 = 0$.
>
> [Functions as Relations](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html) defines [injective functions](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-injective), [surjective functions](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-surjective) and [bijective functions](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-bijective).

> **NOTE:**
>
> **Exercise 3 (Components from an adjacency matrix (2 points))**  
>
> With its vertices in the order $1, 2, 3, 4, 5$, a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) has the [adjacency matrix](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-matrix)
>
> $$\begin{bmatrix}
> 0 & 0 & 1 & 0 & 0
> \\
> 0 & 0 & 0 & 1 & 0
> \\
> 1 & 0 & 0 & 0 & 1
> \\
> 0 & 1 & 0 & 0 & 0
> \\
> 0 & 0 & 1 & 0 & 0
> \end{bmatrix}.$$
>
> How many [connected components](https://morrison-lab.github.io/dsc/chapters/walks.html#def-connected-component) does it have?
>
> 1.  $1$
> 2.  $2$
> 3.  $3$
> 4.  $5$

> **NOTE:**
>
> *Solution 3*. (b). The $1$s above the diagonal are in positions $(1, 3)$, $(2, 4)$ and $(3, 5)$, so the edges are ${\mathopen{}\left\{1, 3\right\}\mathclose{}}$, ${\mathopen{}\left\{2, 4\right\}\mathclose{}}$ and ${\mathopen{}\left\{3, 5\right\}\mathclose{}}$. The [connected components](https://morrison-lab.github.io/dsc/chapters/walks.html#def-connected-component) are ${\mathopen{}\left\{1, 3, 5\right\}\mathclose{}}$ and ${\mathopen{}\left\{2, 4\right\}\mathclose{}}$. Option (c) counts the edges, not the components.
>
> [Special Graphs and Representations](https://morrison-lab.github.io/dsc/chapters/special-graphs.html) reads a graph from its [adjacency matrix](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-matrix), and [Walks, Paths and Connectivity](https://morrison-lab.github.io/dsc/chapters/walks.html) defines connected components.

> **NOTE:**
>
> **Exercise 4 (Vertices of degree 1 in a tree (2 points))**  
>
> A [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) has $16$ vertices, and every vertex has [degree](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-degree) $1$ or $3$. How many vertices of degree $1$ does it have?
>
> 1.  $6$
> 2.  $7$
> 3.  $8$
> 4.  $9$

> **NOTE:**
>
> *Solution 4*. (d). A [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) with $16$ vertices has $15$ edges ([the number of edges of a tree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#thm-tree-edges)), so by the [handshake theorem](https://morrison-lab.github.io/dsc/chapters/graphs.html#thm-handshake) its [degrees](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-degree) add up to $2 \cdot 15 = 30$. If $x$ vertices have degree $1$, the other $16 - x$ have degree $3$, so
>
> $$x + 3 (16 - x) = 30,$$
>
> which gives $48 - 2 x = 30$ and $x = 9$. Check: $9 \cdot 1 + 7 \cdot 3 = 30$.
>
> [Trees and Forests](https://morrison-lab.github.io/dsc/chapters/trees.html) and [Rooted Trees](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html) count the edges of a tree, and [Graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html) proves the handshake theorem.

> **NOTE:**
>
> **Exercise 5 (A state the DFA never enters (2 points))**  
>
> A [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) with inputs $\mathtt{a}$ and $\mathtt{b}$ has this [state-transition table](https://morrison-lab.github.io/dsc/chapters/transition-tables.html#def-transition-table):
>
> | state    | $\mathtt{a}$ | $\mathtt{b}$ |
> |:---------|:------------:|:------------:|
> | $\to p$  |     $p$      |     $q$      |
> | $* \, q$ |     $p$      |     $q$      |
> | $r$      |     $q$      |     $r$      |
>
> Which state is the DFA never in, whatever [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) it reads?
>
> 1.  $p$
> 2.  $q$
> 3.  $r$
> 4.  None: for each state, some string leaves the DFA in it.

> **NOTE:**
>
> *Solution 5*. (c). The [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) starts in $p$. From $p$ and from $q$, both inputs lead to $p$ or $q$, so every [run](https://morrison-lab.github.io/dsc/chapters/automata.html#def-run) stays in $p$ and $q$ and never enters $r$. The empty [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) leaves the DFA in $p$, and $\mathtt{b}$ leaves it in $q$, so (a), (b) and (d) are wrong. The row of $r$ never matters: the DFA [accepts](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-accept) the same strings without it.
>
> [State-Transition Tables](https://morrison-lab.github.io/dsc/chapters/transition-tables.html) shows how to follow a run in a table.

> **NOTE:**
>
> **Exercise 6 (Leaves of a full binary tree (2 points))**  
>
> A [full](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-full-m-ary-tree) $m$-ary tree $T$ with $m = 2$, in which each [internal vertex](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-internal-vertex) has exactly $2$ [children](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-child), has $10$ internal vertices. How many [leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf) does $T$ have?
>
> 1.  $9$
> 2.  $10$
> 3.  $11$
> 4.  $21$

> **NOTE:**
>
> *Solution 6*. (c). By [the count for full](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#thm-full-m-ary-count) $m$-ary trees, a full $m$-ary tree with $i$ [internal vertices](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-internal-vertex) has $(m - 1) i + 1$ [leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf), here $(2 - 1) \cdot 10 + 1 = 11$. Option (d) is the number of vertices, $m i + 1 = 21$.
>
> [Rooted Trees](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html) proves the count.

# Written exercises

Show your work and give reasons for each answer.

> **NOTE:**
>
> **Exercise 7 (Divisibility by 3 gives an equivalence relation (5 points))** Define the [relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-binary-relation) $\sim$ on $\mathbb{Z}$ by
>
> $$a \sim b \quad\text{if}\quad 3 \mid a + 2 b,$$
>
> that is, if $3$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) $a + 2 b$. Prove that $\sim$ is an [equivalence relation](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-relation).

> **NOTE:**
>
> *Solution 7*.
>
> We check the three properties of an [equivalence relation](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-relation).
>
> **[Reflexive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-reflexive).** Let $a \in \mathbb{Z}$. Then $a + 2 a = 3 a$, which $3$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides), so $a \sim a$.
>
> **[Symmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-symmetric-relation).** Let $a, b \in \mathbb{Z}$ with $a \sim b$, so $a + 2 b = 3 k$ for some [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $k$. Then
>
> $$b + 2 a = 3 (a + b) - (a + 2 b) = 3 (a + b) - 3 k = 3 (a + b - k),$$
>
> and $a + b - k$ is an integer, so $b \sim a$.
>
> **[Transitive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-transitive).** Let $a, b, c \in \mathbb{Z}$ with $a \sim b$ and $b \sim c$, so $a + 2 b = 3 k$ and $b + 2 c = 3 l$ for some integers $k$ and $l$. Adding the two equations gives $a + 3 b + 2 c = 3 k + 3 l$, so
>
> $$a + 2 c = 3 (k + l - b),$$
>
> and $k + l - b$ is an integer, so $a \sim c$.
>
> So $\sim$ is an equivalence relation.
>
> Full credit needs all three properties, each proved for arbitrary integers from the definition of divides, with the integer that $3$ multiplies named. Checking a few numbers proves none of them.
>
> [Equivalence Relations and Partitions](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html) defines an equivalence relation, and [Properties of Relations](https://morrison-lab.github.io/dsc/chapters/relation-properties.html) defines the three properties.

> **NOTE:**
>
> **Exercise 8 (Elements of a class (2 points))** List the elements of the [equivalence class](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-class) $[1]$ from $-6$ to $12$, for the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\sim$ of the exercise just before this one.

> **NOTE:**
>
> *Solution 8*. $-5, -2, 1, 4, 7, 10$.
>
> $b \in [1]$ when $1 \sim b$, that is, when $3$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) $1 + 2 b$. Since $1 + 2 b = 3 b - (b - 1)$, that happens exactly when $3$ divides $b - 1$: the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $[1]$ are the [integers](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $3 k + 1$.
>
> Full credit needs all six elements and no others.
>
> [Equivalence Relations and Partitions](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html) defines [equivalence classes](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-class).

> **NOTE:**
>
> **Exercise 9 (Counting the classes (2 points))** How many [equivalence classes](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-class) does the [relation](https://morrison-lab.github.io/mcs/chapters/functions.html#def-relation) $\sim$ of the two exercises just before this one have?

> **NOTE:**
>
> *Solution 9*. Three: $[0]$, $[1]$ and $[2]$.
>
> Since $a + 2 b = (a - b) + 3 b$, $3$ [divides](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides) $a + 2 b$ exactly when $3$ divides $a - b$. So $a \sim b$ exactly when $a$ and $b$ have the same [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) on division by $3$, and there is one class for each of the remainders $0$, $1$ and $2$.
>
> Full credit needs the count $3$ and a reason that names the remainders, or three [classes](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-class) shown to be different and to cover $\mathbb{Z}$.
>
> [Equivalence Relations and Partitions](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html) shows that the [equivalence classes](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-class) [partition](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-set-partition) the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set).

> **NOTE:**
>
> **Exercise 10 (A surjective function of two integers (3 points))** Let $g : \mathbb{Z}\times \mathbb{Z}\to \mathbb{Z}$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(a, b) = 2 a + 3 b$ on the [Cartesian product](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-cartesian-product) $\mathbb{Z}\times \mathbb{Z}$. Prove that $g$ is [surjective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-surjective).

> **NOTE:**
>
> *Solution 10*.
>
> Let $n \in \mathbb{Z}$. Then $(-n, n) \in \mathbb{Z}\times \mathbb{Z}$, and
>
> $$g(-n, n) = 2 (-n) + 3 n = n.$$
>
> So every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) is a value of $g$, and $g$ is [surjective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-surjective).
>
> Full credit needs an arbitrary integer $n$, a pair of integers that $g$ sends to $n$, and the check. Any other pair $(a, b)$ of integers with $2 a + 3 b = n$ is fine, such as $(2 n, -n)$.
>
> [Functions as Relations](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html) defines [surjective functions](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-surjective).

> **NOTE:**
>
> **Exercise 11 (Not injective (2 points))** Show that the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ of the exercise just before this one is not [injective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-injective).

> **NOTE:**
>
> *Solution 11*. $g(3, 0) = 6$ and $g(0, 2) = 6$, but $(3, 0) \ne (0, 2)$. So two different pairs have the same value, and $g$ is not [injective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-injective).
>
> Full credit needs two different pairs with the same value, and both values computed.
>
> [Functions as Relations](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html) defines [injective functions](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-injective).

> **NOTE:**
>
> **Exercise 12 (An inverse function (2 points))** On the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\mathbb{R}$, the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h : \mathbb{R}\to \mathbb{R}$, $h(x) = \dfrac{x^3 + 4}{2}$, is [bijective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-bijective). Find its [inverse](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) $h^{-1}$.

> **NOTE:**
>
> *Solution 12*. Solve $y = \dfrac{x^3 + 4}{2}$ for $x$: $x^3 = 2 y - 4$, so $x = \sqrt[3]{2 y - 4}$, and
>
> $$h^{-1}(y) = \sqrt[3]{2 y - 4}.$$
>
> Check: $h\mathopen{}\left(h^{-1}(y)\right)\mathclose{} = \dfrac{(2 y - 4) + 4}{2} = y$. (Also $h^{-1}\mathopen{}\left(h(x)\right)\mathclose{} = \sqrt[3]{x^3 + 4 - 4} = x$.)
>
> Full credit needs the formula for $h^{-1}$. The check is the way to catch a mistake before you hand it in.
>
> [Inverse Functions and Composition](https://morrison-lab.github.io/dsc/chapters/inverse-functions.html) shows when a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) has an [inverse](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) and how to check one.

> **NOTE:**
>
> **Exercise 13 (Breadth-first search (2 points))** The [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) $G$ has the [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list) below. Each vertex’s [neighbors](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent) are listed in the order the search visits them.
>
> | vertex | neighbors |
> |:------:|:----------|
> |  $a$   | $d, c$    |
> |  $b$   | $f, e$    |
> |  $c$   | $a, e$    |
> |  $d$   | $f, a$    |
> |  $e$   | $b, c, g$ |
> |  $f$   | $d, b, g$ |
> |  $g$   | $f, e$    |
>
> Run [breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-bfs) on $G$ from $d$. List the vertices in the order they are marked.

> **NOTE:**
>
> *Solution 13*. $d, f, a, b, g, c, e$.
>
> The [queue](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue) holds $d$; then $f, a$; then $a, b, g$; then $b, g, c$; then $g, c, e$; and no vertex is marked after $e$.
>
> Full credit needs the whole order; a search that goes from $f$ to $b$ before marking $a$ is depth-first, not breadth-first.
>
> [Graph Search](https://morrison-lab.github.io/dsc/chapters/graph-search.html) traces [breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-bfs) with its queue.

> **NOTE:**
>
> **Exercise 14 (Distances from the search (2 points))** Give `dist` of each vertex of $G$ after the [breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-bfs) from $d$ in the exercise just before this one.

> **NOTE:**
>
> *Solution 14*.
>
> | vertex | $d$ | $f$ | $a$ | $b$ | $g$ | $c$ | $e$ |
> |:-------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
> | `dist` | $0$ | $1$ | $1$ | $2$ | $2$ | $2$ | $3$ |
>
> Each vertex gets `dist` one more than the vertex whose list it was found in: $e$ is found in $b$’s list, so `dist`$(e) = 3$. By [the theorem on breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#thm-bfs-distance), each `dist` is the [distance](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-graph-distance) from $d$.
>
> Full credit needs all seven distances.
>
> [Graph Search](https://morrison-lab.github.io/dsc/chapters/graph-search.html) traces breadth-first search with its [queue](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue).

> **NOTE:**
>
> **Exercise 15 (Depth-first search (2 points))** Run [depth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-dfs) from $d$ on the [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) $G$ above, visiting each vertex’s [neighbors](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent) in the listed order. List the vertices in the order they are marked.

> **NOTE:**
>
> *Solution 15*. $d, f, b, e, c, a, g$.
>
> From $d$ the search goes to $f$, then $b$, then $e$, then $c$, then $a$, whose [neighbors](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-adjacent) $d$ and $c$ are already marked. It returns to $e$, whose last neighbor $g$ is not yet marked.
>
> Full credit needs the whole order; a search that finishes $f$’s list before going deeper is breadth-first, not depth-first.
>
> [Graph Search](https://morrison-lab.github.io/dsc/chapters/graph-search.html) traces [depth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-dfs).

> **NOTE:**
>
> **Exercise 16 (Bipartite or not (2 points))** Is the [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) $G$ above [bipartite](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-bipartite)? If it is, give the two [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of vertices. If it is not, give a [cycle](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-cycle) of [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd) length.

> **NOTE:**
>
> *Solution 16*. Yes: $V_1 = {\mathopen{}\left\{b, c, d, g\right\}\mathclose{}}$ and $V_2 = {\mathopen{}\left\{a, e, f\right\}\mathclose{}}$. Every edge, $df$, $da$, $fb$, $fg$, $ac$, $be$, $ce$ and $ge$, has one end in each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set). These are the vertices at even and at [odd](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-odd) [distance](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-graph-distance) from $d$ in the [breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-bfs).
>
> Full credit needs the two sets, and a check of every edge or the reason they work.
>
> [Special Graphs and Representations](https://morrison-lab.github.io/dsc/chapters/special-graphs.html) defines [bipartite graphs](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-bipartite).

> **NOTE:**
>
> **Exercise 17 (Designing a DFA (3 points))** Let $L$ be the [language](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-formal-language) of the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) over ${\mathopen{}\left\{\mathtt{a}, \mathtt{b}\right\}\mathclose{}}$ with exactly two $\mathtt{b}$s, such as $\mathtt{bb}$ and $\mathtt{abaab}$, but not $\mathtt{b}$ or $\mathtt{bbab}$. Give a [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) that [accepts](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-accept) exactly the strings in $L$, as a [state-transition table](https://morrison-lab.github.io/dsc/chapters/transition-tables.html#def-transition-table) or a [state diagram](https://morrison-lab.github.io/dsc/chapters/automata.html#def-state-diagram).

> **NOTE:**
>
> *Solution 17*.
>
> | state      | $\mathtt{a}$ | $\mathtt{b}$ |
> |:-----------|:------------:|:------------:|
> | $\to s_0$  |    $s_0$     |    $s_1$     |
> | $s_1$      |    $s_1$     |    $s_2$     |
> | $* \, s_2$ |    $s_2$     |    $s_3$     |
> | $s_3$      |    $s_3$     |    $s_3$     |
>
> The [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) counts the $\mathtt{b}$s up to $3$. Reading $\mathtt{a}$ never changes the state. The only accepting state is $s_2$. $s_3$ is a [dead state](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dead-state): once the DFA has read three $\mathtt{b}$s, no more input can bring the count back to two.
>
> Full credit needs a correct DFA with a next state for every state and input, and the initial state and the accepting state marked. Other correct DFAs are fine.
>
> [Deterministic Finite Automata](https://morrison-lab.github.io/dsc/chapters/dfa.html) designs DFAs by deciding what each state must remember.

> **NOTE:**
>
> **Exercise 18 (The meaning of each state (2 points))** Look at each state of your [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) from the exercise just before this one.
>
> Say what the DFA has read when it is in that state.

> **NOTE:**
>
> *Solution 18*. For the [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) of the solution:
>
> - $s_0$: a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) with no $\mathtt{b}$.
> - $s_1$: a string with exactly one $\mathtt{b}$.
> - $s_2$: a string with exactly two $\mathtt{b}$s.
> - $s_3$: a string with three or more $\mathtt{b}$s.
>
> Full credit needs a meaning for every state that matches its transitions: reading $\mathtt{a}$ keeps the count, and reading $\mathtt{b}$ adds one to it.
>
> [Deterministic Finite Automata](https://morrison-lab.github.io/dsc/chapters/dfa.html) designs DFAs by deciding what each state must remember.

> **NOTE:**
>
> **Exercise 19 (Two runs (2 points))**  
>
> Give the [run](https://morrison-lab.github.io/dsc/chapters/automata.html#def-run) of your [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) for $L$, from the exercise two before this one, on $\mathtt{babaa}$ and on $\mathtt{bbab}$.

> **NOTE:**
>
> *Solution 19*. With the [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) of the solution:
>
> - $\mathtt{babaa}$: $s_0, s_1, s_1, s_2, s_2, s_2$, which ends in $s_2$, so the DFA [accepts](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-accept) $\mathtt{babaa}$.
> - $\mathtt{bbab}$: $s_0, s_1, s_2, s_2, s_3$, which ends in $s_3$, so the DFA rejects $\mathtt{bbab}$.
>
> Full credit needs both runs, each starting at the initial state, with one more state than the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) has symbols. A correct DFA must accept $\mathtt{babaa}$ and reject $\mathtt{bbab}$.
>
> [State Machines](https://morrison-lab.github.io/dsc/chapters/automata.html) defines a run.

> **NOTE:**
>
> **Exercise 20 (Inorder (2 points))** In Racket, store the empty [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) as `'()`, and the [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) with root label $x$, left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) $L$ and right subtree $R$ as the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) [`(list x L R)`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29 "list in the Racket documentation").
>
> ``` racket
> (define T
>   '(k (d (b () ())
>          (g (e () ()) ()))
>       (p ()
>          (s (r () ()) ()))))
> ```
>
> Write the [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) of $T$.

> **NOTE:**
>
> *Solution 20*. $b, d, e, g, k, p, r, s$.
>
> The root $k$ has left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) rooted at $d$ and right subtree rooted at $p$. $g$ has only a left [child](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-child), $e$; $p$ has only a right child, $s$; and $s$ has only a left child, $r$. [Inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) lists the left subtree, then the root, then the right subtree.
>
> Full credit needs the whole order.
>
> [Tree Traversals](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html) defines the three orders.

> **NOTE:**
>
> **Exercise 21 (Postorder (2 points))** Write the [postorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-postorder) of the [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) $T$ of the exercise just before this one.

> **NOTE:**
>
> *Solution 21*. $b, e, g, d, r, s, p, k$.
>
> [Postorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-postorder) lists the left [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree), then the right subtree, then the root. So the root $k$ comes last, and just before it comes $p$, the root of $k$’s right subtree, whose own postorder ends with $p$.
>
> Full credit needs the whole order.
>
> [Tree Traversals](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html) defines the three orders.

> **NOTE:**
>
> **Exercise 22 (Counting vertices with one child in Racket (3 points))** Store [binary trees](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) as in the [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) exercise above. Write a recursive Racket [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) `(one-child t)` that returns the number of vertices of the binary tree `t` that have exactly one nonempty [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree).

> **NOTE:**
>
> *Solution 22*.
>
> ``` racket
> (define (one-child t)
>   (if (empty? t)
>       0
>       (+ (if (equal? (empty? (second t)) (empty? (third t))) 0 1)
>          (one-child (second t))
>          (one-child (third t)))))
> ```
>
> The root of `t` counts when exactly one of [`(empty? (second t))`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation") and [`(empty? (third t))`](https://docs.racket-lang.org/reference/pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29 "empty? in the Racket documentation") is true, and the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) adds the counts of the two [subtrees](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree).
>
> Full credit needs a base case for the empty [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree), a correct test for one nonempty subtree, and recursive calls on both subtrees whose results are added.
>
> [Tree Traversals](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#sec-racket-trees) stores [binary trees](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) in Racket and writes recursive functions on them.

> **NOTE:**
>
> **Exercise 23 (Its value on the tree (2 points))** What does `(one-child T)` return for the [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) `T` of the [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) and [postorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-postorder) exercises above?

> **NOTE:**
>
> *Solution 23*. `3`. The vertices with exactly one nonempty [subtree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-subtree) are $g$ (only a left [child](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-child), $e$), $p$ (only a right child, $s$) and $s$ (only a left child, $r$).
>
> Full credit needs the value $3$, from your [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) or from counting those vertices in $T$.
>
> [Tree Traversals](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#sec-racket-trees) stores [binary trees](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) in Racket.

Back to top
