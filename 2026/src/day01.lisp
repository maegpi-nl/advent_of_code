;; Advent of Code 2026
;; Day 1
;; Mat's Answer Donut Steel
;; 2026-12-10

(defparameter *puzzle-input* #p"../input/real/day01.txt")

(defun load-input-from-file (puzzle-input)
  (with-open-file (in puzzle-input
		      :direction :input)
	     (loop :for line := (read-line in nil)
			      :while line
		   :collect (parse-integer line)))
	   )

(defparameter *puzzle-data*
  (load-input-from-file *puzzle-input*))

(defparameter *uid*  (make-hash-table))

(defun get-unique (value-list)
  (remove-duplicates value-list))

(defun get-count (key data)
  (count key data))

(defun add-uid-hash (value-list)
  (let* ((keys (get-unique value-list)))
    (loop
      :for x in keys
      :do (setf (gethash x *uid*) (get-count x value-list)))))

(add-uid-hash *puzzle-data*)

;; Debugging print all key-value
;; (defun print-uid-hash (key value)
;;   (format t "UID: ~S, Count: ~S~%" key value))

;; (format t "Hashmap of counts~%")
;; (maphash #'print-uid-hash *uid*)

(defun get-max-uid (hash-table)
  (let ((max-key nil)
	    (max-count 0))
	(maphash (lambda (key value)
		   (when (> value max-count)
		     (setf max-key key
			   max-count value)))
		 hash-table)
	(values max-key max-count)))

(defun multiple-top-uids (uid-hash)
  (let* ((total 1))
    (dotimes (i 3 total)
      (let ((max-key (get-max-uid uid-hash)))
      (setf total (* total max-key))
      (remhash max-key uid-hash)
      (format t "Iteration ~S: Top Key: ~S, Total: ~S~%" i max-key total)))))

;; Part 1 Answer
(format t "Top three UID's multipled: ~S~%" (multiple-top-uids *uid*))

(defun get-min-uid (hash-table)
  (let ((min-key nil)
	    (min-count 10))
	(maphash (lambda (key value)
		   (when (< value min-count)
		     (setf min-key key
			   min-count value)))
		 hash-table)
	(values min-key min-count)))

(defun multiple-bottom-uids (uid-hash)
  (let* ((total 1))
    (dotimes (i 3 total)
      (let ((min-key (get-min-uid uid-hash)))
      (setf total (* total min-key))
      (remhash min-key uid-hash)
      (format t "Iteration ~S: Bottom Key: ~S, Total: ~S~%" i min-key total)))))

;; Part 2 Answer
(format t "Bottom three UID's multipled: ~S~%" (multiple-bottom-uids *uid*))
