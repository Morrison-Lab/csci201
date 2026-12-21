#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 3: power sets
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab3.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab3-test.rkt` does the same
;; and prints a count.
;;
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; distribute and sublists may return their lists in any order;
;; subsets must return them in the order the handout shows.
;; ------------------------------------------------------------

;; Adapted from Kameron Decker Harris's Lab 3 tests
;; for CSCI 201 at Western Washington University, Fall 2026.

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab3.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab3.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab3.rkt" name))))
   submission-ns))

(define distribute (lookup 'distribute))
(define sublists (lookup 'sublists))
(define element-ordered? (lookup 'element-ordered?))
(define length-ordered? (lookup 'length-ordered?))
(define subsets (lookup 'subsets))

;; The same lists, in any order, each as often.
(define (same-lists? a b)
  (and (list? a)
       (equal? (sort (map ~a a) string<?) (sort (map ~a b) string<?))))

;; ------------------------------------------------------------
;; Exercise 5: distribute
;; ------------------------------------------------------------

(test-case "distribute 7 onto three lists"
  (check same-lists?
         (distribute 7 '((1 2 3) (4 5) (1 1 1)))
         '((7 1 2 3) (7 4 5) (7 1 1 1))))
(test-case "distribute onto no lists"
  (check-equal? (distribute 7 '()) '()))
(test-case "distribute onto the empty list"
  (check-equal? (distribute 'a '(())) '((a))))

;; ------------------------------------------------------------
;; Exercise 6: sublists
;; ------------------------------------------------------------

(test-case "sublists of the empty list"
  (check-equal? (sublists '()) '(())))
(test-case "sublists '(1 2)"
  (check same-lists? (sublists '(1 2)) '(() (1) (2) (1 2))))
(test-case "sublists '(1 2 3)"
  (check same-lists? (sublists '(1 2 3))
         '(() (1) (2) (3) (1 2) (1 3) (2 3) (1 2 3))))
(test-case "sublists '(1 2 3 4)"
  (check same-lists? (sublists '(1 2 3 4))
         '(() (1) (2) (3) (4)
           (1 2) (1 3) (1 4) (2 3) (2 4) (3 4)
           (1 2 3) (1 2 4) (1 3 4) (2 3 4)
           (1 2 3 4))))

;; ------------------------------------------------------------
;; Exercise 7: element-ordered?
;; ------------------------------------------------------------

(test-case "element-ordered? '(1 2 3) '(1 2 4)"
  (check-true (element-ordered? '(1 2 3) '(1 2 4))))
(test-case "element-ordered? '(1 2 5) '(1 2 3)"
  (check-false (element-ordered? '(1 2 5) '(1 2 3))))
(test-case "element-ordered? of equal lists"
  (check-true (element-ordered? '(4 7 9) '(4 7 9))))
(test-case "element-ordered? '(1 3 5 8) '(1 3 6 7)"
  (check-true (element-ordered? '(1 3 5 8) '(1 3 6 7))))
(test-case "element-ordered? '(2) '(1)"
  (check-false (element-ordered? '(2) '(1))))

;; ------------------------------------------------------------
;; Exercise 8: length-ordered?
;; ------------------------------------------------------------

(test-case "length-ordered? shorter first"
  (check-true (length-ordered? '(3 4) '(1 2 3))))
(test-case "length-ordered? longer first"
  (check-false (length-ordered? '(1 2 3) '(3 4))))
(test-case "length-ordered? same length"
  (check-true (length-ordered? '(1 2) '(1 3))))
(test-case "length-ordered? same length, reversed"
  (check-false (length-ordered? '(1 3) '(1 2))))
(test-case "sort with length-ordered?"
  (check-equal? (sort '((1 1 1 1) (3 2 1) (1 2 3) (5 5)) length-ordered?)
                '((5 5) (1 2 3) (3 2 1) (1 1 1 1))))

;; ------------------------------------------------------------
;; Exercise 9: subsets
;; ------------------------------------------------------------

(test-case "subsets of the empty list"
  (check-equal? (subsets '()) '(())))
(test-case "subsets '(1 2)"
  (check-equal? (subsets '(1 2)) '(() (1) (2) (1 2))))
(test-case "subsets '(1 2 3 4)"
  (check-equal? (subsets '(1 2 3 4))
                '(() (1) (2) (3) (4)
                  (1 2) (1 3) (1 4) (2 3) (2 4) (3 4)
                  (1 2 3) (1 2 4) (1 3 4) (2 3 4)
                  (1 2 3 4))))
(test-case "subsets '(3 1 2) has 8 lists"
  (check-equal? (length (subsets '(3 1 2))) 8))
