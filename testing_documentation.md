# Testing Documentation
## Project: Student Marks Management System
## Internship: YuvaIntern – Week 2

### 1. Objective
To verify that the Student Marks Management System works correctly after debugging and fixing the identified issues.

### 2. Test Cases

### 2. Test Cases

**TC-01: Valid Menu Choice**
- Test Input: `1`
- Expected Result: Add Student option should work.
- Actual Result: Valid option recognized.
- Status: Pass

**TC-02: Marks Above 100**
- Test Input: `150`
- Expected Result: Reject marks.
- Actual Result: Invalid marks message displayed.
- Status: Pass

**TC-03: Negative Marks**
- Test Input: `-20`
- Expected Result: Reject marks.
- Actual Result: Invalid marks message displayed.
- Status: Pass

**TC-04: Non-Numeric Marks**
- Test Input: `abc`
- Expected Result: Display validation error.
- Actual Result: Numeric input error displayed.
- Status: Pass

**TC-05: Empty Student Name**
- Test Input: Blank name.
- Expected Result: Reject empty name.
- Actual Result: Error message displayed.
- Status: Pass

**TC-06: View Student Records**
- Test Input: Option `2`.
- Expected Result: Display all records.
- Actual Result: Records displayed without IndexError.
- Status: Pass

**TC-07: Save Student Records**
- Test Input: Option `3`.
- Expected Result: Save records to file.
- Actual Result: Records saved successfully.
- Status: Pass

**TC-08: Invalid File Record**
- Test Input: `Amit, abc`
- Expected Result: Skip invalid record.
- Actual Result: Invalid record skipped without crashing.
- Status: Pass

**TC-09: Load Saved Records**
- Test Input: Restart program.
- Expected Result: Previously saved records should load.
- Actual Result: Saved records appeared.
- Status: Pass

**TC-10: Automatic Save on Exit**
- Test Input: Add `TestUser, 90` and select option `4`.
- Expected Result: Save records before exit.
- Actual Result: Records saved successfully.
- Status: Pass

**TC-11: Reload After Automatic Save**
- Test Input: Restart program.
- Expected Result: `TestUser, 90` should appear.
- Actual Result: Record appeared after restart.
- Status: Pass

### 3. Testing Summary
The application was manually tested using valid and invalid inputs. The identified errors were corrected, and the application successfully completed the tested operations.

### 4. Conclusion
The debugging and testing process improved the reliability of the Student Marks Management System. Input validation, file handling, error handling, and data persistence were verified through manual testing.