#lang racket

;; ------------------------------------------------------------
;; Tests for Lab 7: walks in graphs
;; CSCI 201, Winter 2027
;;
;; Put this file in the same folder as your lab7.rkt,
;; open it in DrRacket and click Run.
;; If every test passes, nothing is printed;
;; otherwise each failing test is named.
;; From a terminal, `raco test lab7-test.rkt` does the same
;; and prints a count.
;;
;; A function you have not defined yet fails its own tests
;; without stopping the others.
;; ------------------------------------------------------------

(require rackunit racket/runtime-path)

(define-runtime-path submission-path "lab7.rkt")

(dynamic-require submission-path #f)
(define submission-ns (module->namespace submission-path))

;; Look up a definition in lab7.rkt.
;; If it is missing, return a function that fails the test calling it.
(define (lookup name)
  (namespace-variable-value
   name #t
   (lambda ()
     (lambda args
       (fail (format "~a is not defined in lab7.rkt" name))))
   submission-ns))

(define others (lookup 'others))
(define adjacency (lookup 'adjacency))
(define walk? (lookup 'walk?))
(define all-different? (lookup 'all-different?))
(define path? (lookup 'path?))
(define count-walks (lookup 'count-walks))

;; Graphs for the tests, written out so they do not depend on adjacency.
;; c5 is the cycle u, v, w, x, y, u.
(define c5 '((u v y) (v u w) (w v x) (x w y) (y x u)))
;; star has a center z joined to each of p, q and r.
(define star '((z p q r) (p z) (q z) (r z)))

;; ------------------------------------------------------------
;; Task 1: others
;; ------------------------------------------------------------

(test-case "others in the empty edge list"
  (check-equal? (others 'p '()) '()))
(test-case "others finds both ends, in order"
  (check-equal? (others 'z '((z p) (q z) (p q) (z r))) '(p q r)))
(test-case "others of a vertex on no edge"
  (check-equal? (others 's '((p q) (q r))) '()))

;; ------------------------------------------------------------
;; Task 2: adjacency
;; ------------------------------------------------------------

(test-case "adjacency of no vertices"
  (check-equal? (adjacency '() '((p q))) '()))
(test-case "adjacency keeps a vertex on no edge"
  (check-equal? (adjacency '(p q s) '((p q))) '((p q) (q p) (s))))
(test-case "adjacency of the star"
  (check-equal? (adjacency '(z p q r) '((z p) (q z) (z r))) star))

;; ------------------------------------------------------------
;; Task 3: walk?
;; ------------------------------------------------------------

(test-case "one vertex is a walk"
  (check-true (walk? c5 '(w))))
(test-case "a walk around the cycle"
  (check-true (walk? c5 '(u v w x y u))))
(test-case "a walk can go back"
  (check-true (walk? star '(p z q z p))))
(test-case "two vertices that are not adjacent"
  (check-false (walk? c5 '(u v x))))
(test-case "a vertex is not adjacent to itself"
  (check-false (walk? star '(z z))))

;; ------------------------------------------------------------
;; Task 4: all-different?
;; ------------------------------------------------------------

(test-case "all-different? of the empty list"
  (check-true (all-different? '())))
(test-case "all-different? with no repeats"
  (check-true (all-different? '(u v w x))))
(test-case "all-different? with a repeat that is not next to itself"
  (check-false (all-different? '(u v w v x))))

;; ------------------------------------------------------------
;; Task 5: path?
;; ------------------------------------------------------------

(test-case "a path in the cycle"
  (check-true (path? c5 '(y u v w))))
(test-case "a walk that is not a path"
  (check-false (path? c5 '(u v w x y u))))
(test-case "a list that is not a walk is not a path"
  (check-false (path? star '(p q))))

;; ------------------------------------------------------------
;; Task 7: count-walks
;; ------------------------------------------------------------

(test-case "count-walks of length 0"
  (check-equal? (count-walks c5 'u 'u 0) 1)
  (check-equal? (count-walks c5 'u 'v 0) 0))
(test-case "count-walks of length 1"
  (check-equal? (count-walks c5 'u 'y 1) 1)
  (check-equal? (count-walks c5 'u 'w 1) 0))
(test-case "count-walks of length 2 in the star"
  (check-equal? (count-walks star 'z 'z 2) 3)
  (check-equal? (count-walks star 'p 'q 2) 1))
(test-case "count-walks of length 3 and 4 in the cycle"
  (check-equal? (count-walks c5 'u 'x 3) 1)
  (check-equal? (count-walks c5 'u 'w 4) 4))
(test-case "count-walks around the cycle"
  (check-equal? (count-walks c5 'u 'u 5) 2))
