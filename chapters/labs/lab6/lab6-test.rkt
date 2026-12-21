#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 6: counting the work recursion does
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab6.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab6-test.rkt` does the same
;; and prints a count.
;;
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; ------------------------------------------------------------

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab6.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab6.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab6.rkt" name))))
   submission-ns))

(define fib (lookup 'fib))
(define fib-calls (lookup 'fib-calls))
(define fib-iter (lookup 'fib-iter))
(define fast-fib (lookup 'fast-fib))

;; ------------------------------------------------------------
;; Exercise 1: fib
;; ------------------------------------------------------------

(test-case "fib 1"
  (check-equal? (fib 1) 1))
(test-case "fib 2"
  (check-equal? (fib 2) 1))
(test-case "fib 6"
  (check-equal? (fib 6) 8))
(test-case "fib 20"
  (check-equal? (fib 20) 6765))

;; ------------------------------------------------------------
;; Exercise 2: fib-calls
;; ------------------------------------------------------------

(test-case "fib-calls 1"
  (check-equal? (fib-calls 1) 1))
(test-case "fib-calls 2"
  (check-equal? (fib-calls 2) 1))
(test-case "fib-calls 12"
  (check-equal? (fib-calls 12) 287))
(test-case "fib-calls 20"
  (check-equal? (fib-calls 20) 13529))

;; ------------------------------------------------------------
;; Exercise 6: fib-iter
;; ------------------------------------------------------------

(test-case "fib-iter with k = 1 returns a"
  (check-equal? (fib-iter 5 8 1) 5))
(test-case "fib-iter steps the pair along"
  (check-equal? (fib-iter 5 8 3) 13))

;; ------------------------------------------------------------
;; Exercise 7: fast-fib
;; ------------------------------------------------------------

(test-case "fast-fib 1"
  (check-equal? (fast-fib 1) 1))
(test-case "fast-fib 2"
  (check-equal? (fast-fib 2) 1))
(test-case "fast-fib agrees with fib up to 20"
  (for ([n (in-range 1 21)])
    (check-equal? (fast-fib n) (fib n) (format "fast-fib ~a" n))))
;; A fast-fib that calls itself twice would take hours on 50,
;; so this test gives up after 5 seconds.
(test-case "fast-fib 50, within 5 seconds"
  (define answer (box 'too-slow))
  (define worker (thread (lambda () (set-box! answer (fast-fib 50)))))
  (unless (sync/timeout 5 worker)
    (kill-thread worker))
  (check-equal? (unbox answer) 12586269025))
