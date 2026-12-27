# Midterm 3 Study Guide

Code

What to be able to do, what to reread and what to practice

Published

Last modified: 2026-12-26 21:01:53 (PST)

Check these skills before Midterm 3 on Friday, March 12, in the order of the lectures. You will have the [note sheet](../chapters/note-sheets/midterm-3.llms.md) during the exam. It gives many of the definitions, but not all of the [theorems](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem): it leaves out the [test for an Euler circuit](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#thm-euler-circuit), for example.

1.  Try each row’s exercise on paper before you open its solution. Some rows have an example instead, and many of the examples give their answer right away. For those rows, first find what the example is about, such as a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges). Then write your own answer before you read what the example says.
2.  If you get stuck, reread the part of the notes that the skill links to.
3.  When you can do the rows, take [Practice Midterm 3](../chapters/practice-exams/midterm-3.llms.md) in 50 minutes.
4.  Come back to the rows that match the exercises you missed.

This guide is not a list of the exam’s questions.

# Relations

| Can you… | Practice |
|:---|:---|
| write a [relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-binary-relation) as a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [ordered pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair)? | [Rock, paper, scissors](https://morrison-lab.github.io/dsc/chapters/relations.html#exr-beats) exercise |
| draw the [directed graph of a relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-relation-digraph), and write its [matrix](https://morrison-lab.github.io/dsc/chapters/relations.html#def-relation-matrix)? | [The directed graph of “beats”](https://morrison-lab.github.io/dsc/chapters/relations.html#exm-relation-digraph) example and [matrices of two relations](https://morrison-lab.github.io/dsc/chapters/relations.html#exm-relation-matrix) example |
| say whether a relation is [reflexive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-reflexive)? | [Reflexive or not](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exm-reflexive-or-not) example |
| say whether a relation is [symmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-symmetric-relation), and whether it is [antisymmetric](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-antisymmetric)? | [Symmetric or not](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exm-symmetric-or-not) example and [antisymmetric or not](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exm-antisymmetric-or-not) example |
| find three [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) that show that a relation is not [transitive](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-transitive)? | [Does rock beat paper?](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exr-beats-transitive) exercise, then [transitive or not](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exm-transitive-or-not) example |
| say whether a [partial order](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-partial-order) is a [total order](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#def-total-order)? | [Comparing powers of 2 by “divides”](https://morrison-lab.github.io/dsc/chapters/relation-properties.html#exr-powers-of-two-order) exercise |
| prove that a relation is an [equivalence relation](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-relation)? | [Having the same length is an equivalence relation](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#exm-same-length) example and [integers with an even difference](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#exm-equivalence-relation) example |
| find the [equivalence class](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-class) of an element? | [Hours that look the same on a clock](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#exr-clock-classes) exercise |
| split a set into a [partition](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-set-partition)? | [Grouping words by their first letter](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#exr-first-letter) exercise |
| find the [inverse](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-inverse-relation) of a relation, and the [composition](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#def-relation-composition) of two relations? | [Reversing “teaches”](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#exr-teaches-inverse) exercise and [two bus rides in a row](https://morrison-lab.github.io/dsc/chapters/relation-composition.html#exr-bus-stops) exercise |

Table 1: [Relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-binary-relation) skills.

# Functions

| Can you… | Practice |
|:---|:---|
| say whether a [relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-binary-relation) is [a function](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#thm-function-relation)? | [Relations that are functions and relations that are not](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#exm-function-or-not) example |
| say whether an [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the [codomain](https://morrison-lab.github.io/mcs/chapters/functions.html#def-codomain) is in the [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image-of-subset) of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)? | [Writing a string twice](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#exr-dup-odd) exercise |
| prove that a function is [injective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-injective), or give two [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) that show it is not? | [An injective proof and a counterexample](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#exm-injective-proof) example |
| prove that a function is [surjective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-surjective), or give a missed value? | [A surjective proof and a missed value](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#exm-surjective-proof) example |
| prove that a function is [bijective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#def-bijective)? | [Flipping a string is bijective](https://morrison-lab.github.io/dsc/chapters/functions-as-relations.html#exm-bijective-or-not) example |
| find an [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function), or explain why there is none? | [Undoing “the next day”](https://morrison-lab.github.io/dsc/chapters/inverse-functions.html#exr-next-day) exercise and [no way back to one key](https://morrison-lab.github.io/mcs/chapters/functions.html#exr-hash-invertible) exercise |
| find the inverse function of a function given by a [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression)? | [An invertible function and a noninvertible function](https://morrison-lab.github.io/mcs/chapters/functions.html#exm-inverse-function) example |
| find a value of a [composition](https://morrison-lab.github.io/mcs/chapters/functions.html#def-composition) of two functions, in the right order? | [Padding and then doubling a string](https://morrison-lab.github.io/dsc/chapters/inverse-functions.html#exr-dup-after-pad) exercise |
| use the [pigeonhole principle](https://morrison-lab.github.io/mcs/chapters/counting.html#thm-pigeonhole)? | [One concerto each weekday](https://morrison-lab.github.io/mcs/chapters/counting.html#exr-concerto-week) exercise |

Table 2: [Function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) skills.

# Graphs

| Can you… | Practice |
|:---|:---|
| find the [degree](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-degree) of each [vertex](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) of a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges), and [add up the degrees](https://morrison-lab.github.io/dsc/chapters/graphs.html#thm-handshake)? | [Adding up the cables](https://morrison-lab.github.io/dsc/chapters/graphs.html#exr-degree-sum) exercise |
| explain why no graph has a given list of degrees? | [Counting friends at a party](https://morrison-lab.github.io/dsc/chapters/graphs.html#exr-party-friends) exercise and [degrees that no graph has](https://morrison-lab.github.io/dsc/chapters/graphs.html#exm-degree-list) example |
| count the [edges](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) of a [complete graph](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-complete-graph)? | [A chess tournament](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#exr-round-robin) exercise |
| say whether a graph is [bipartite](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-bipartite)? | [The cube graph is bipartite](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#exm-cube-bipartite) example |
| say whether two graphs are [isomorphic](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-isomorphism)? | [Two descriptions of one network](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#exr-same-network) exercise |
| write the [adjacency list](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-list) and the [adjacency matrix](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#def-adjacency-matrix) of a graph? | [Two adjacency lists](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#exm-adjacency-list) example and [the adjacency matrix of the office graph](https://morrison-lab.github.io/dsc/chapters/special-graphs.html#exm-adjacency-matrix) example |
| say whether a [walk](https://morrison-lab.github.io/dsc/chapters/walks.html#def-walk) is a [trail](https://morrison-lab.github.io/dsc/chapters/walks.html#def-trail), and whether it is a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path)? | [Walks, trails and paths](https://morrison-lab.github.io/dsc/chapters/walks.html#exm-trail-path) example |
| say whether a graph is [connected](https://morrison-lab.github.io/dsc/chapters/walks.html#def-connected), and find its [connected components](https://morrison-lab.github.io/dsc/chapters/walks.html#def-connected-component)? | [Two cut cables](https://morrison-lab.github.io/dsc/chapters/walks.html#exr-cut-cables) exercise, then [the components of the cut office](https://morrison-lab.github.io/dsc/chapters/walks.html#exm-connected-component) example |
| find the [distance](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-graph-distance) between two vertices? | [The fewest cables](https://morrison-lab.github.io/dsc/chapters/graph-search.html#exr-office-distance) exercise |
| run [breadth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-bfs) by hand, with its [queue](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-queue)? | [Breadth-first search in the office graph](https://morrison-lab.github.io/dsc/chapters/graph-search.html#exm-bfs-trace) example |
| run [depth-first search](https://morrison-lab.github.io/dsc/chapters/graph-search.html#def-dfs) by hand? | [Exploring as far as you can](https://morrison-lab.github.io/dsc/chapters/graph-search.html#exr-follow-first) exercise |
| use the degrees to say whether a graph has an [Euler circuit](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#thm-euler-circuit) or an [Euler trail](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#thm-euler-trail)? | [No walk over each bridge once](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#exm-konigsberg-euler) example and [where an Euler trail can start](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#exm-euler-trail) example |
| find a [Hamiltonian cycle](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#def-hamiltonian-cycle)? | [A tour of the office](https://morrison-lab.github.io/dsc/chapters/euler-hamiltonian.html#exr-office-tour) exercise |

Table 3: [Graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) skills.

# Trees

| Can you… | Practice |
|:---|:---|
| say whether a [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) is a [tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree)? | [Trees and graphs that are not trees](https://morrison-lab.github.io/dsc/chapters/trees.html#exm-trees-or-not) example |
| find the [cycle](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-cycle) that one more [edge](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) makes in a tree? | [One pipe too many](https://morrison-lab.github.io/dsc/chapters/trees.html#exr-extra-pipe) exercise |
| find the [level](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-level) of a [vertex](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges) of a [rooted tree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-rooted-tree)? | [Passing the news](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exr-phone-calls) exercise |
| find the [leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-leaf) and the [height](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-height) of a rooted tree? | [Leaves of the phone tree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exm-tree-leaf) example and [the height of the phone tree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exm-tree-height) example |
| find the [number of edges of a tree](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#thm-tree-edges) from its number of [vertices](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-graph-vertices-edges)? | [Counting the calls](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exr-all-calls) exercise and [joining two phone trees](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exr-join-phone-trees) exercise |
| find [the number of internal vertices from the number of leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#thm-full-m-ary-count), or the other way around, in a tree where [every internal vertex has the same number of children](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-full-m-ary-tree)? | [A tournament of three-player games](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exr-three-player-games) exercise |
| find [the most leaves](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#thm-leaf-bound) that a tree of a given height can have, when each vertex has at most three [children](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#def-tree-child)? | [People called in the fourth round](https://morrison-lab.github.io/dsc/chapters/rooted-trees.html#exr-fourth-round) exercise |
| find [the most vertices](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#thm-binary-size) that a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) of a given height can have? | [The largest binary tree of a given height](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#exr-largest-size) exercise |
| write the [preorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-preorder) of a binary tree? | [Root first](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exr-root-first) exercise |
| write the [inorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-inorder) and the [postorder](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-postorder) of a binary tree? | [Inorder of a nine-vertex tree](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-inorder) example and [postorder of the same tree](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-postorder) example |
| write the [level order](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#def-level-order) of a binary tree? | [Level by level](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exr-level-by-level) exercise |
| read a binary tree that is stored as a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) [in Racket](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#sec-racket-trees)? | [A binary tree in Racket](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exr-racket-tree) exercise |
| write a [recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion) on a binary tree in Racket? | [Size and height in Racket](https://morrison-lab.github.io/dsc/chapters/tree-traversals.html#exm-racket-height) example |

Table 4: [Tree](https://morrison-lab.github.io/dsc/chapters/trees.html#def-tree) skills.

# Finite automata

| Can you… | Practice |
|:---|:---|
| draw the [state diagram](https://morrison-lab.github.io/dsc/chapters/automata.html#def-state-diagram) of a [state machine](https://morrison-lab.github.io/dsc/chapters/automata.html#def-state-machine)? | [The state diagram of the door](https://morrison-lab.github.io/dsc/chapters/automata.html#exm-door-diagram) example |
| write the [run](https://morrison-lab.github.io/dsc/chapters/automata.html#def-run) of a state machine? | [Following the door](https://morrison-lab.github.io/dsc/chapters/automata.html#exr-door-run) exercise |
| read a [DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) from a [state-transition table](https://morrison-lab.github.io/dsc/chapters/transition-tables.html#def-transition-table), and say whether it [accepts](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-accept) a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)? | [Reading a DFA from a table](https://morrison-lab.github.io/dsc/chapters/transition-tables.html#exr-table-trace) exercise |
| describe the [language of a DFA](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-automaton-language) in words, and say what each state records? | [What the table’s DFA accepts](https://morrison-lab.github.io/dsc/chapters/transition-tables.html#exm-table-language) example |
| design a DFA for a given language? | [Recognizing decimal numerals](https://morrison-lab.github.io/dsc/chapters/dfa.html#exr-decimal-numeral) exercise and [counting 0s modulo 3](https://morrison-lab.github.io/dsc/chapters/dfa.html#exm-zeros-mod-3) example |
| change a DFA so that it accepts exactly [the strings that it rejected](https://morrison-lab.github.io/dsc/chapters/dfa.html#thm-complement-dfa)? | [The strings that fail the check](https://morrison-lab.github.io/dsc/chapters/dfa.html#exm-pairs-complement) example |
| explain why a language needs [at least a given number of states](https://morrison-lab.github.io/dsc/chapters/dfa.html#cor-fewest-states)? | [A smaller machine for the same job](https://morrison-lab.github.io/dsc/chapters/dfa.html#exr-two-states) exercise |

Table 5: [Finite automaton](https://morrison-lab.github.io/dsc/chapters/dfa.html#def-dfa) skills.

# Skills from the earlier midterms

A proof that a [relation](https://morrison-lab.github.io/dsc/chapters/relations.html#def-binary-relation) is an [equivalence relation](https://morrison-lab.github.io/dsc/chapters/equivalence-relations.html#def-equivalence-relation) can start from the definition of [“divides”](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-divides), which the Midterm 3 note sheet does not give. If such a proof is hard, go back to the proof rows of the [Midterm 1 Study Guide](../chapters/midterm-1-study-guide.llms.md#tbl-sg1-proofs). If a [recursive function](https://morrison-lab.github.io/mcs/chapters/recursion.html#rem-racket-recursion) on a [binary tree](https://morrison-lab.github.io/dsc/chapters/binary-trees.html#def-binary-tree) is hard to write, go back to the recursion rows of the [Midterm 2 Study Guide](../chapters/midterm-2-study-guide.llms.md#tbl-sg2-recursion).

Back to top
