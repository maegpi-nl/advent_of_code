;; Advent of Code 2026
;; Day 3
;; Mat's Answer Donut Steel
;; 2026-12-16

;;; Configuration

(defparameter *puzzle-input* #p"../input/real/day03.txt")
(defparameter *debug* T)

;;; Input

(defun load-input-from-file (puzzle-input)
  (with-open-file (stream puzzle-input
			  :direction
			  :input)
    (let ((data (make-hash-table)))
      (loop
	:for line = (read-line stream nil)
	:for index from 0
	:while line
	:do (setf (gethash index data) line))
      data)))

(defparameter *puzzle-data*
  (load-input-from-file *puzzle-input*))

;;; Debugging

(defun debug-print (label value)
  (when *debug*
    (format *trace-output* "[DEBUG] ~A: ~S~%"
	    label value))
  value)

(defun debug-print-trees (tree-map)
  (loop
    :for k being the hash-keys of tree-map
      :using (hash-value v)
    :do
       (format t "Line ~D: ~A~%" k v)))

;;; Helper Functions

;; (defun get-longest-list (top bottom)
;;   (let ((max-length 0))
;;     (if (= (length top) (length bottom))
;; 	(setf min-length (length top))
;; 	(if (< (length top) (length bottom))
;; 	    (setf max-length (length bottom))
;; 	(setf max-length (length top))))
;;     max-length))

;; (defun get-shortest-list (top bottom)
;;   (let ((min-length 0))
;;     (if (= (length top) (length bottom))
;; 	(setf min-length (length top))
;; 	(if (> (length top) (length bottom))
;; 	    (setf min-length (length bottom))
;; 	(setf min-length (length top))))
;;     ;;    (debug-print "top" top)
;;     ;;    (debug-print "bottom" bottom)
;;     ;;    (debug-print "min-length" min-length)
;;     min-length))

(defun get-shortest-list (top bottom)
  (if (>= (length top) (length bottom))
      (values bottom top)
      (values top bottom)))

;;; need to do (i,j) for shortest and same (k,l) for longest. Same loop style but need independant because shortest and longest wont always been the same size. I'm sure there's some perm or combo equation for this.

(defun crawl-lines (top bottom size)
  (let ((hit 0))
    (multiple-value-bind
	  (shortest longest)
	(get-shortest-list top bottom)
      (debug-print "Looking for size" size)
      
      (when (and shortest longest)
	(debug-print "(shortest longest)" (list shortest longest ))
	(loop
	  :for i below (- (length shortest) 1)
	:do
	   (debug-print "i" i)
	   (loop
	     :for j from (+ i 1) below (length shortest)
	     :do
		(debug-print "(i, j)" (list i j))

	     :when
	     (and (= (- (nth j shortest) (nth i shortest)) size)
		  (find (nth j shortest) longest)
		  (find (nth i shortest) longest))

	     :do
		(debug-print "Square Found! Size" size) 
	(incf hit))))
      hit)))

(defun get-tree-position (line)
  (loop
    :for element across line
    :for index from 0
    :when (char= element #\#)
      :collect index))

(defun find-trees (map-table)
  (let ((tree-table (make-hash-table)))
    (loop
      :for k being the hash-keys of map-table
	:using (hash-value v)
      :do (format t "Line ~D: ~A~%" k v)
	  (setf (gethash k tree-table) (get-tree-position v)))
    (debug-print-trees tree-table)
    tree-table))


;;; Part 1

(defun solve-part-1 (data-table)
  (let ((total-squares 0)
	(position-table (find-trees data-table))
	(max-size 0))
    (if (> (length (gethash 0 data-table)) (hash-table-count data-table))
	(setf max-size (hash-table-count data-table))
	(setf max-size (length (gethash 0 data-table))))
    (loop
      :for i from 1 below max-size
      :do
	 (loop
	   :for j from 1 below (hash-table-count data-table)
	   :do
	      (setf total-squares
		    (incf total-squares
	      (crawl-lines
	 (gethash j position-table)
	 (gethash (- j i) position-table)
	 i)))))
    total-squares))



;;; Execution

(defun main ()
  (let* ((data (load-input-from-file *puzzle-input*))
	 (part-1 (solve-part-1 data)))
    (format t "Part 1: ~A~%" part-1)))

(main)
