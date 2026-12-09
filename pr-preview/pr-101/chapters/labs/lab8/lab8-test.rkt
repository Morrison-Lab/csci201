#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 8: binary search trees
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab8.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab8-test.rkt` does the same
;; and prints a count.
;;
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; ------------------------------------------------------------

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab8.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab8.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab8.rkt" name))))
   submission-ns))

(define leaves (lookup 'leaves))
(define all-less? (lookup 'all-less?))
(define all-greater? (lookup 'all-greater?))
(define bst? (lookup 'bst?))
(define bst-member? (lookup 'bst-member?))
(define bst-insert (lookup 'bst-insert))
(define list->bst (lookup 'list->bst))
(define tree-sort (lookup 'tree-sort))
(define inorder (lookup 'inorder))
(define height (lookup 'height))
(define balanced (lookup 'balanced))
(define chain (lookup 'chain))

;; A binary search tree for the tests:
;;          8
;;        /   \
;;       3     12
;;      / \      \
;;     1   6      15
;;        /
;;       4
(define S '(8 (3 (1 () ()) (6 (4 () ()) ())) (12 () (15 () ()))))

;; ------------------------------------------------------------
;; Task 1: leaves
;; ------------------------------------------------------------

(test-case "leaves of one vertex"
  (check-equal? (leaves '(3 () ())) 1))
(test-case "leaves of S"
  (check-equal? (leaves S) 3))
(test-case "leaves of a tree with only left children"
  (check-equal? (leaves '(3 (2 (1 () ()) ()) ())) 1))

;; ------------------------------------------------------------
;; Tasks 2 and 3: all-less?, all-greater?
;; ------------------------------------------------------------

(test-case "all-less? and all-greater? of the empty tree"
  (check-true (all-less? '() 0))
  (check-true (all-greater? '() 0)))
(test-case "all-less? looks at every label"
  (check-true (all-less? S 16))
  (check-false (all-less? S 15)))
(test-case "all-greater? looks at every label"
  (check-true (all-greater? S 0))
  (check-false (all-greater? S 4)))

;; ------------------------------------------------------------
;; Task 4: bst?
;; ------------------------------------------------------------

(test-case "the empty tree is a binary search tree"
  (check-true (bst? '())))
(test-case "S is a binary search tree"
  (check-true (bst? S)))
(test-case "a child on the wrong side"
  (check-false (bst? '(8 (9 () ()) ()))))
(test-case "a label on the wrong side of a vertex further up"
  (check-false (bst? '(8 (3 () (10 () ())) (12 () ())))))
(test-case "a repeated label"
  (check-false (bst? '(8 (8 () ()) ()))))

;; ------------------------------------------------------------
;; Task 5: bst-member?
;; ------------------------------------------------------------

(test-case "bst-member? in the empty tree"
  (check-false (bst-member? 4 '())))
(test-case "bst-member? finds labels at every level"
  (check-true (bst-member? 8 S))
  (check-true (bst-member? 12 S))
  (check-true (bst-member? 4 S))
  (check-true (bst-member? 15 S)))
(test-case "bst-member? of numbers not in S"
  (check-false (bst-member? 5 S))
  (check-false (bst-member? 0 S))
  (check-false (bst-member? 13 S)))

;; ------------------------------------------------------------
;; Task 7: bst-insert
;; ------------------------------------------------------------

(test-case "bst-insert into the empty tree"
  (check-equal? (bst-insert 4 '()) '(4 () ())))
(test-case "bst-insert a new leaf"
  (check-equal? (bst-insert 5 S)
                '(8 (3 (1 () ()) (6 (4 () (5 () ())) ())) (12 () (15 () ())))))
(test-case "bst-insert a label already there"
  (check-equal? (bst-insert 6 S) S))

;; ------------------------------------------------------------
;; Task 8: list->bst
;; ------------------------------------------------------------

(test-case "list->bst of the empty list"
  (check-equal? (list->bst '()) '()))
(test-case "list->bst builds S"
  (check-equal? (list->bst '(8 3 12 1 6 15 4)) S))
(test-case "list->bst in another order gives another tree"
  (check-equal? (list->bst '(3 8 1))
                '(3 (1 () ()) (8 () ()))))

;; ------------------------------------------------------------
;; Task 9: inorder, tree-sort
;; ------------------------------------------------------------

(test-case "inorder of the empty tree"
  (check-equal? (inorder '()) '()))
(test-case "inorder of S"
  (check-equal? (inorder S) '(1 3 4 6 8 12 15)))

(test-case "tree-sort of the empty list"
  (check-equal? (tree-sort '()) '()))
(test-case "tree-sort sorts"
  (check-equal? (tree-sort '(8 3 12 1 6 15 4)) '(1 3 4 6 8 12 15)))
(test-case "tree-sort keeps each number once"
  (check-equal? (tree-sort '(6 2 6 9 2 1)) '(1 2 6 9)))

;; ------------------------------------------------------------
;; Task 11: height, balanced, chain
;; ------------------------------------------------------------

(test-case "height of the empty tree"
  (check-equal? (height '()) -1))
(test-case "height of one vertex"
  (check-equal? (height '(3 () ())) 0))
(test-case "balanced is the tree built from its list"
  (check-equal? balanced
                '(40 (20 (10 () ()) (30 () ()))
                     (60 (50 () ()) (70 () ())))))
(test-case "chain is the tree built from its list"
  (check-equal? chain
                '(10 () (20 () (30 () (40 () (50 () (60 () (70 () ())))))))))
(test-case "height of balanced"
  (check-equal? (height balanced) 2))
(test-case "height of chain"
  (check-equal? (height chain) 6))
