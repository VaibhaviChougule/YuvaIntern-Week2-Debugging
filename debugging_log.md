## BUG-01: Menu Choice Comparison Error

### 1. Problem Identified
The program displayed "Invalid choice" even when the user entered a valid menu option.

### 2. Steps to Reproduce
1. Run debugging_practice.py.
2. Enter 1 as the menu choice.

### 3. Actual Result
The program displayed "Invalid choice! Please try again."

### 4. Expected Result
The program should recognize the selected menu option.

### 5. Root Cause
The input() function returns a string, but the original conditions compared the input with integers.

### 6. Solution
Changed the comparisons to use string values such as "1", "2", and "3".

### 7. Status
Fixed and tested successfully.



## BUG-02: Missing Marks Validation

### 1. Problem Identified
The program accepted marks greater than 100. For example, when the user entered 150, the program displayed "Student added successfully!"

### 2. Steps to Reproduce
1. Run `debugging_practice.py`.
2. Select option 1 (Add Student).
3. Enter a student name.
4. Enter 150 as the marks.

### 3. Actual Result
The program accepted 150 marks and displayed "Student added successfully!"

### 4. Expected Result
The program should accept marks only between 0 and 100 and reject invalid marks.

### 5. Root Cause
The original program did not contain any validation to check the permitted marks range.

### 6. Solution
Added a condition to check whether marks are less than 0 or greater than 100. Also added handling for non-numeric marks and empty student names.

### 7. Status
Fixed and tested successfully.


## BUG-03: IndexError While Viewing Student Records

### 1. Problem Identified
The program displayed the student record but then crashed with an `IndexError` while viewing students.

### 2. Steps to Reproduce
1. Run `debugging_practice.py`.
2. Select option 1 (Add Student).
3. Enter a student name and valid marks.
4. Select option 2 (View Students).

### 3. Actual Result
The program displayed the student record and then raised an `IndexError` because it tried to access a student record that did not exist.

### 4. Expected Result
The program should display all available student records without crashing.

### 5. Root Cause
The loop used `range(len(students) + 1)`, which attempted to access one extra index beyond the list's valid range.

### 6. Solution
Replaced the incorrect loop with `enumerate(students, start=1)` to safely display all existing student records.

### 7. Status
Fixed and tested successfully.



## BUG-04: File Handling Error

### 1. Problem Identified
The program crashed when trying to save student records into `students.txt`.

### 2. Steps to Reproduce
1. Run `debugging_practice.py`.
2. Create the `students.txt` file.
3. Select option 1 (Add Student).
4. Enter a student name and valid marks.
5. Select option 3 (Save Students).

### 3. Actual Result
The program raised an `io.UnsupportedOperation: not writable` error.

### 4. Expected Result
The program should save student records successfully into `students.txt`.

### 5. Root Cause
The file was opened in read mode (`"r"`), but the program attempted to write data using `file.write()`.

### 6. Solution
Changed the file opening mode from `"r"` to `"w"` so that the program could write student records into the file.

### 7. Status
Fixed and tested successfully.


## BUG-05: Invalid Record Handling While Loading Students

### 1. Problem Identified
The program needed to handle invalid or corrupted student records in `students.txt` without stopping execution.

### 2. Steps to Reproduce
1. Open `students.txt`.
2. Add an invalid record such as `Amit, abc`.
3. Save the file.
4. Run `debugging_practice.py`.

### 3. Actual Result
The program needed additional error handling to prevent invalid marks from interrupting the loading process.

### 4. Expected Result
The program should identify and skip invalid records while continuing to load valid student records.

### 5. Root Cause
The original file-loading logic did not adequately validate each record or handle invalid marks during conversion to an integer.

### 6. Solution
Added validation inside the file-reading loop using `try-except`. The program now checks student names and marks, skips invalid records, and displays the line number of each invalid record.

### 7. Status
Fixed and tested successfully. The program displayed `Skipping invalid record on line 5.` and continued to the main menu without crashing.
