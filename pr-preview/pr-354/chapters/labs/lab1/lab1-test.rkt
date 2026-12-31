#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 1: Racket basics and functions
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab1.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab1-test.rkt` does the same
;; and prints a count.
;;
;; Your lab1.rkt does not need to (provide ...) anything:
;; this file reads its definitions directly,
;; as DrRacket's interactions window does after you click Run.
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; ------------------------------------------------------------

;; Adapted from Kameron Decker Harris's Lab 1 tests
;; for CSCI 201 at Western Washington University, Fall 2026.

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab1.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab1.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab1.rkt" name))))
   submission-ns))

(define square (lookup 'square))
(define triple (lookup 'triple))
(define average (lookup 'average))
(define nonzero? (lookup 'nonzero?))
(define even-and-positive? (lookup 'even-and-positive?))
(define between-0-and-10? (lookup 'between-0-and-10?))
(define rest-items (lookup 'rest-items))
(define third-item (lookup 'third-item))
(define add-to-front (lookup 'add-to-front))
(define make-pair (lookup 'make-pair))
(define first-is-positive? (lookup 'first-is-positive?))

;; ------------------------------------------------------------
;; Exercise 4: square
;; ------------------------------------------------------------

(test-case "square 5" (check-equal? (square 5) 25))
(test-case "square 0" (check-equal? (square 0) 0))
(test-case "square -4" (check-equal? (square -4) 16))

;; ------------------------------------------------------------
;; Exercise 5: triple
;; ------------------------------------------------------------

(test-case "triple 4" (check-equal? (triple 4) 12))
(test-case "triple 0" (check-equal? (triple 0) 0))
(test-case "triple -3" (check-equal? (triple -3) -9))

;; ------------------------------------------------------------
;; Exercise 6: average
;; ------------------------------------------------------------

(test-case "average 4 10" (check-equal? (average 4 10) 7))
(test-case "average 0 0" (check-equal? (average 0 0) 0))
(test-case "average -2 2" (check-equal? (average -2 2) 0))
(test-case "average 1 2" (check-equal? (average 1 2) 3/2))

;; ------------------------------------------------------------
;; Exercise 7: nonzero?
;; ------------------------------------------------------------

(test-case "nonzero? 5" (check-true (nonzero? 5)))
(test-case "nonzero? 0" (check-false (nonzero? 0)))
(test-case "nonzero? -5" (check-true (nonzero? -5)))

;; ------------------------------------------------------------
;; Exercise 8: even-and-positive?
;; ------------------------------------------------------------

(test-case "even-and-positive? 8" (check-true (even-and-positive? 8)))
(test-case "even-and-positive? -4" (check-false (even-and-positive? -4)))
(test-case "even-and-positive? 3" (check-false (even-and-positive? 3)))
(test-case "even-and-positive? 0" (check-false (even-and-positive? 0)))

;; ------------------------------------------------------------
;; Exercise 9: between-0-and-10?
;; ------------------------------------------------------------

(test-case "between-0-and-10? 7" (check-true (between-0-and-10? 7)))
(test-case "between-0-and-10? 12" (check-false (between-0-and-10? 12)))
(test-case "between-0-and-10? 0" (check-true (between-0-and-10? 0)))
(test-case "between-0-and-10? 10" (check-true (between-0-and-10? 10)))
(test-case "between-0-and-10? -1" (check-false (between-0-and-10? -1)))

;; ------------------------------------------------------------
;; Exercise 12: rest-items
;; ------------------------------------------------------------

(test-case "rest-items '(a b c)" (check-equal? (rest-items '(a b c)) '(b c)))
(test-case "rest-items '(1)" (check-equal? (rest-items '(1)) '()))

;; ------------------------------------------------------------
;; Exercise 13: third-item
;; ------------------------------------------------------------

(test-case "third-item '(a b c d)" (check-equal? (third-item '(a b c d)) 'c))
(test-case "third-item '(1 2 3)" (check-equal? (third-item '(1 2 3)) 3))

;; ------------------------------------------------------------
;; Exercise 14: add-to-front
;; ------------------------------------------------------------

(test-case "add-to-front 'x '(a b c)"
  (check-equal? (add-to-front 'x '(a b c)) '(x a b c)))
(test-case "add-to-front 1 '()"
  (check-equal? (add-to-front 1 '()) '(1)))

;; ------------------------------------------------------------
;; Exercise 15: make-pair
;; ------------------------------------------------------------

(test-case "make-pair 'a 'b" (check-equal? (make-pair 'a 'b) '(a b)))
(test-case "make-pair 1 2" (check-equal? (make-pair 1 2) '(1 2)))

;; ------------------------------------------------------------
;; Exercise 16: first-is-positive?
;; ------------------------------------------------------------

(test-case "first-is-positive? '(3 4 5)"
  (check-true (first-is-positive? '(3 4 5))))
(test-case "first-is-positive? '(-1 4 5)"
  (check-false (first-is-positive? '(-1 4 5))))
(test-case "first-is-positive? '(0 4 5)"
  (check-false (first-is-positive? '(0 4 5))))
