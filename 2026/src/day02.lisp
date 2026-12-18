;; Advent of Code p2026
;; Day 2
;; Mat's Answer Donut Steel
;; 2026-12-10

(defparameter *puzzle-input* #p"../input/real/day02.txt")

(defun load-input-from-file (puzzle-input)
  (with-open-file (stream puzzle-input
		      :direction :input)
    (loop
      :for line = (read-line stream nil)
      :while line
      :collect  line)))

(defparameter *puzzle-data*
  (first (load-input-from-file *puzzle-input*)))
(defparameter *step-list* "roygbv")

;; ### DEBUG PRINT ###
;; (defun print-data (data)
;;   (loop
;;     :for x in data
;;     :do (loop
;; 	  :for char across x
;; 			   :do (format t "step: ~c~%" char))))
;; (print-data *puzzle-data*)
;; ### DEBUG PRINT ###

(format t "puzzle ~S~%" *puzzle-data*)

;; Part 1 Solution
(defun count-steps (distance goal)
  (let* ((position (mod distance 6))
	 (steps 0))
    (setf position (mod (1+ position) 6))
    (incf steps 1)
  (loop
    :while (char/= (char *step-list* position) goal)
    :do (setf position (mod (1+ position) 6))
	(incf steps 1))
    steps))

(defun get-distance (steps)
  (let* ((distance 0))
    (loop
      :for char across steps
      :do (setf distance (+ distance (count-steps distance char))))
    distance))

(defun print-distance (input)
  (format t "Number of steps: ~S~%" (get-distance input)))

(print-distance *puzzle-data*)

;; ### BUBBLE SORT NOT USED ###
;; (defun bubble-sort (input)
;;   (let* ((len (length input))
;;     (switch nil)
;;     (A nil)
;;     (B nil)
;;     (bubble (copy-seq input)))
;;   (loop
;;     :for i from 1 below len
;;     :do (setf A (char bubble (- i 1)))
;; 	(setf B (char bubble i))
;; 	(if (> (position A  *step-list*) (position B *step-list*))
;; 	    (progn
;; 	     (setf (char bubble (- i 1)) B)
;; 	     (setf (char bubble i) A)
;; 	     (setf switch T))))
;;     (when switch
;; 	(setf bubble (bubble-sort bubble)))
;;     bubble))

;; (defun print-bubble (input)
;;   (let* ((sorted (bubble-sort input)))
;;   (format t "Sorted Output: ~S~%Number of sorted steps: ~S~%" sorted (get-distance sorted))))

;; (print-bubble *puzzle-data*)

;; ### BUBBLE SORT NOT USED ###

;; Part 2 Solution
(defun flip-flop-sort (input)
  (let* ((target nil)
	 (target-count 0)
	 (step 0)
	 (flip-flop (make-string 0)))
    (loop
      :for i below 6
      :do (setf target (char *step-list* (mod step 6)))
	  (setf target-count (count target input))
	  (setf flip-flop (concatenate 'string flip-flop (make-string target-count
					      :initial-element target)))
	  (incf step 5))
    flip-flop))

(defun print-flip-flop (input)
  (let* ((flip-flop (flip-flop-sort input)))
  (format t "Flip-Flop Output: ~S~%Number of FF steps: ~S~%" flip-flop (get-distance flip-flop))))

(print-flip-flop *puzzle-data*)


