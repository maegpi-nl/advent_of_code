;;;; aoc-2026.asd
;;;; Advent of Code 2026

(asdf:defsystem "aoc-2026"
  :description "Advent of Code 2026 solutions in Common Lisp"
  :author "Maegpi-NL"
  :license "MIT"
  :version "0.1.0"
  :serial t
  :components
  ((:module "src"
    :components
    ((:file "day01")
     (:file "day02")))))
