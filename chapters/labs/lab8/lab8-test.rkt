#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 8: relations as lists of pairs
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

(define targets (lookup 'targets))
(define inverse (lookup 'inverse))
(define add-all (lookup 'add-all))
(define pair-with (lookup 'pair-with))
(define compose (lookup 'compose))
(define subrelation? (lookup 'subrelation?))
(define antisymmetric? (lookup 'antisymmetric?))

;; The same elements, in any order, each as often.
(define (same-lists? a b)
  (and (list? a)
       (equal? (sort (map ~a a) string<?) (sort (map ~a b) string<?))))

;; ------------------------------------------------------------
;; Exercise 1: targets
;; ------------------------------------------------------------

(test-case "targets in the empty relation"
  (check-equal? (targets '() 'a) '()))
(test-case "targets keeps the order of the pairs"
  (check-equal? (targets '((a x) (b x) (a y) (c z) (a w)) 'a) '(x y w)))
(test-case "targets of a value in one pair"
  (check-equal? (targets '((a x) (b x) (a y)) 'b) '(x)))
(test-case "targets of a value in no pair"
  (check-equal? (targets '((a x) (b x)) 'x) '()))

;; ------------------------------------------------------------
;; Exercise 2: inverse
;; ------------------------------------------------------------

(test-case "inverse of the empty relation"
  (check-equal? (inverse '()) '()))
(test-case "inverse reverses each pair, in order"
  (check-equal? (inverse '((a x) (b y) (b x))) '((x a) (y b) (x b))))
(test-case "inverse keeps a pair (a a)"
  (check-equal? (inverse '((a a) (a b))) '((a a) (b a))))

;; ------------------------------------------------------------
;; Exercise 4: add-all
;; ------------------------------------------------------------

(test-case "add-all of the empty list"
  (check same-lists? (add-all '() '(p q)) '(p q)))
(test-case "add-all to the empty list"
  (check same-lists? (add-all '(p q) '()) '(p q)))
(test-case "add-all leaves out what is already there"
  (check same-lists? (add-all '(p q r) '(q s)) '(p q r s)))
(test-case "add-all of pairs"
  (check same-lists? (add-all '((a x) (b y)) '((b y))) '((a x) (b y))))

;; ------------------------------------------------------------
;; Exercise 5: pair-with
;; ------------------------------------------------------------

(test-case "pair-with the empty list"
  (check-equal? (pair-with 'a '()) '()))
(test-case "pair-with keeps the order"
  (check-equal? (pair-with 'a '(x y z)) '((a x) (a y) (a z))))

;; ------------------------------------------------------------
;; Exercise 6: compose
;; ------------------------------------------------------------

(test-case "compose with the empty relation"
  (check-equal? (compose '() '((a x))) '())
  (check-equal? (compose '((x p)) '()) '()))
(test-case "compose follows R, then Q"
  (check same-lists?
         (compose '((x p) (x q) (y r)) '((a x) (b y) (c z)))
         '((a p) (a q) (b r))))
(test-case "compose lists each pair once"
  (check same-lists?
         (compose '((x p) (y p) (y q)) '((a x) (a y) (b y)))
         '((a p) (a q) (b p) (b q))))
(test-case "compose uses R first"
  (check-equal? (compose '((m n)) '((k m))) '((k n)))
  (check-equal? (compose '((k m)) '((m n))) '()))

;; ------------------------------------------------------------
;; Exercise 7: subrelation?
;; ------------------------------------------------------------

(test-case "the empty relation is a subrelation"
  (check-true (subrelation? '() '((a x)))))
(test-case "subrelation? in any order"
  (check-true (subrelation? '((b y) (a x)) '((a x) (c z) (b y)))))
(test-case "subrelation? with a missing pair"
  (check-false (subrelation? '((a x) (b y)) '((a x) (y b)))))
(test-case "a nonempty relation is not a subrelation of the empty one"
  (check-false (subrelation? '((a x)) '())))

;; ------------------------------------------------------------
;; Exercise 8: antisymmetric?
;; ------------------------------------------------------------

(test-case "the empty relation is antisymmetric"
  (check-true (antisymmetric? '())))
(test-case "pairs (a a) do not break antisymmetry"
  (check-true (antisymmetric? '((a a) (b b) (a b)))))
(test-case "a chain is antisymmetric"
  (check-true (antisymmetric? '((p q) (q r) (r s)))))
(test-case "a pair and its reverse are not antisymmetric"
  (check-false (antisymmetric? '((p q) (q r) (r q)))))
