#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 5: recursion on lists
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab5.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab5-test.rkt` does the same
;; and prints a count.
;;
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; ------------------------------------------------------------

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab5.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab5.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab5.rkt" name))))
   submission-ns))

(define sum-list (lookup 'sum-list))
(define remove-all (lookup 'remove-all))
(define rev (lookup 'rev))
(define insert (lookup 'insert))
(define insertion-sort (lookup 'insertion-sort))

;; ------------------------------------------------------------
;; Exercise 2: sum-list
;; ------------------------------------------------------------

(test-case "sum-list of the empty list"
  (check-equal? (sum-list '()) 0))
(test-case "sum-list of one number"
  (check-equal? (sum-list '(7)) 7))
(test-case "sum-list '(1 2 3 4)"
  (check-equal? (sum-list '(1 2 3 4)) 10))
(test-case "sum-list with negative numbers"
  (check-equal? (sum-list '(5 -2 -3 4)) 4))

;; ------------------------------------------------------------
;; Exercise 3: remove-all
;; ------------------------------------------------------------

(test-case "remove-all from the empty list"
  (check-equal? (remove-all 3 '()) '()))
(test-case "remove-all removes every copy"
  (check-equal? (remove-all 3 '(3 1 3 2 3)) '(1 2)))
(test-case "remove-all of a missing value"
  (check-equal? (remove-all 9 '(1 2 3)) '(1 2 3)))
(test-case "remove-all of symbols"
  (check-equal? (remove-all 'b '(a b c b)) '(a c)))
(test-case "remove-all of every element"
  (check-equal? (remove-all 0 '(0 0 0)) '()))

;; ------------------------------------------------------------
;; Exercise 4: rev
;; ------------------------------------------------------------

(test-case "rev of the empty list"
  (check-equal? (rev '()) '()))
(test-case "rev of one element"
  (check-equal? (rev '(a)) '(a)))
(test-case "rev '(1 2 3)"
  (check-equal? (rev '(1 2 3)) '(3 2 1)))
(test-case "rev keeps inner lists whole"
  (check-equal? (rev '((1 2) (3 4) 5)) '(5 (3 4) (1 2))))
(test-case "rev twice gives the list back"
  (check-equal? (rev (rev '(4 8 15 16 23 42))) '(4 8 15 16 23 42)))

;; ------------------------------------------------------------
;; Exercise 7: insert
;; ------------------------------------------------------------

(test-case "insert into the empty list"
  (check-equal? (insert 5 '()) '(5)))
(test-case "insert at the front"
  (check-equal? (insert 1 '(2 4 6)) '(1 2 4 6)))
(test-case "insert in the middle"
  (check-equal? (insert 5 '(2 4 6)) '(2 4 5 6)))
(test-case "insert at the end"
  (check-equal? (insert 9 '(2 4 6)) '(2 4 6 9)))
(test-case "insert a copy of an element"
  (check-equal? (insert 4 '(2 4 6)) '(2 4 4 6)))

;; ------------------------------------------------------------
;; Exercise 8: insertion-sort
;; ------------------------------------------------------------

(test-case "insertion-sort of the empty list"
  (check-equal? (insertion-sort '()) '()))
(test-case "insertion-sort '(3 1 2)"
  (check-equal? (insertion-sort '(3 1 2)) '(1 2 3)))
(test-case "insertion-sort keeps repeated numbers"
  (check-equal? (insertion-sort '(5 3 5 1 3)) '(1 3 3 5 5)))
(test-case "insertion-sort of a sorted list"
  (check-equal? (insertion-sort '(1 2 3 4)) '(1 2 3 4)))
(test-case "insertion-sort of a reversed list"
  (check-equal? (insertion-sort '(9 7 5 3 1)) '(1 3 5 7 9)))
