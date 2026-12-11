#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 2: approximating pi
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab2.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab2-test.rkt` does the same
;; and prints a count.
;;
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; ------------------------------------------------------------

;; Adapted from Kameron Decker Harris's Lab 2 tests
;; for CSCI 201 at Western Washington University, Fall 2026.
;; Those tests checked only that the answer was within the tolerance of pi,
;; which the starter's (lambda (tolerance) pi) passed unchanged;
;; these check the value the series gives.

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab2.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab2.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab2.rkt" name))))
   submission-ns))

(define make-pi (lookup 'make-pi))
(define pi-sum (lookup 'pi-sum))

;; The series' partial sums agree with these to about 15 digits;
;; allow for rounding in a different order of operations.
(define (close? a b)
  (and (real? a) (< (abs (- a b)) 1e-9)))

;; ------------------------------------------------------------
;; pi-sum
;; ------------------------------------------------------------

(test-case "pi-sum stops when the next term is below the tolerance"
  (check-equal? (pi-sum 4.0 101.0 1.5 0.1) 1.5))
(test-case "pi-sum 4.0 1.0 0.0 0.1"
  (check close? (pi-sum 4.0 1.0 0.0 0.1) 3.09162380666784))
(test-case "pi-sum from the second row of the table"
  (check close? (pi-sum -4.0 3.0 4.0 0.1) 3.09162380666784))
(test-case "pi-sum 4.0 1.0 0.0 1.0 adds two terms"
  (check close? (pi-sum 4.0 1.0 0.0 1.0) 2.6666666666666665))

;; ------------------------------------------------------------
;; make-pi
;; ------------------------------------------------------------

(test-case "make-pi 0.1" (check close? (make-pi 0.1) 3.09162380666784))
(test-case "make-pi 0.01" (check close? (make-pi 0.01) 3.136592684838816))
(test-case "make-pi 0.001" (check close? (make-pi 0.001) 3.1410926536210413))
(test-case "make-pi 0.0001" (check close? (make-pi 0.0001) 3.1415426535898248))

(test-case "make-pi returns a floating-point number"
  (check-true (flonum? (make-pi 0.1))))
(test-case "make-pi returns its value, so it can be added"
  (check close? (+ (make-pi 0.1) (make-pi 0.1)) 6.18324761333568))

;; Within the tolerance of pi, as the original tests checked.
(for-each
 (lambda (tolerance)
   (test-case (format "make-pi ~a is within ~a of pi" tolerance tolerance)
     (check-true (< (abs (- (make-pi tolerance) pi)) tolerance))))
 (list 0.01 0.001 0.0001))
