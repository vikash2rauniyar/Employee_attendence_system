Project Report: Employee Attendance Management System

Institution: Rungta International Skills University
School: School of Computer Science and Engineering
Course: B.Tech / CSE / First Sem / Section – J
Subject: Programming Fundamentals and Logic Building Using Python ("RU-100-01-0021")
Problem Statement No.: 35
Date of Allocation: 14th October 2026
Date of Submission: 16th November 2026

---

1. Problem Definition

Organizations need a simple and reliable way to manage employee information and maintain daily attendance records.

The objective of this project is to develop a menu-driven Python 3 console application that allows users to add, view, search, update, and delete employee details.

The system also allows users to mark and update daily attendance as Present ("P"), Absent ("A"), or Leave ("L").

It provides individual, monthly, and date-wise attendance reports along with an attendance dashboard.

All employee and attendance data is stored automatically in text and CSV files for persistent storage.

2. Objectives

1. Generate unique sequential employee IDs starting from "E101".
2. Store employee information using Python dictionaries inside a list.
3. Maintain employee names, departments, and attendance records.
4. Validate employee IDs, employee details, date formats ("YYYY-MM-DD"), and attendance status codes ("P", "A", "L").
5. Prevent duplicate attendance entries for the same employee on the same date.
6. Allow users to update and delete employee information.
7. Allow users to update previously marked attendance.
8. Generate individual, monthly, and date-wise attendance reports.
9. Calculate attendance percentages accurately.
10. Display overall attendance statistics through a dashboard.
11. Automatically save employee data in "attendance.txt".
12. Automatically export attendance information to "attendance.csv".
13. Maintain data persistence when the application is restarted.
14. Support the previous three-field TXT storage format.

3. Programming Concepts Used

- Lists: Maintain the collection of employee dictionaries in the "employees" list.
- Dictionaries: Represent employee information using "id", "name", "department", and "records".
- Functions: Divide the application into smaller modules such as "load_data()", "save_data()", "export_to_csv()", "generate_employee_id()", "find_employee()", "add_employee()", "mark_attendance()", and reporting functions.
- Conditional Statements: Control menu selection, input validation, and employee operations.
- Loops: Process employee records, attendance data, and menu operations.
- File Handling: Read and write employee information using TXT and CSV files.
- Exception Handling: Handle file errors, invalid dates, and program interruptions.
- Date and Time Module: Validate dates and generate monthly attendance reports.
- OS Module: Manage file paths, check file existence, and replace temporary files.
- CSV Module: Export employee and attendance information into CSV format.

4. Data Storage Format

The system uses two files for storing information.

4.1 TXT File ("attendance.txt")

Each employee record is stored in pipe-separated format containing Employee ID, Name, Department, and Attendance Records.

Example:

E101|Aman|Computer Science|2026-08-01:P,2026-08-02:P,2026-08-03:A,2026-08-04:L

The previous three-field format is also supported. If an old record does not contain department information, the system assigns "Not Assigned" as the default department.

4.2 CSV File ("attendance.csv")

The system automatically creates and updates a CSV file.

CSV columns:

Employee ID,Employee Name,Department,Date,Status

Example:

E101,Aman,Computer Science,2026-08-01,P
E101,Aman,Computer Science,2026-08-02,P
E101,Aman,Computer Science,2026-08-03,A
E101,Aman,Computer Science,2026-08-04,L

The CSV file can be opened using Microsoft Excel or other spreadsheet applications.

5. System Workflow

1. Startup: "load_data()" reads existing employee information from "attendance.txt" and populates the employee list. The CSV file is also refreshed automatically.
2. Add Employee (Option 1): Takes employee name and department, generates a unique Employee ID, adds the employee, and saves the information.
3. View All Employees (Option 2): Displays all registered employees with their IDs, names, departments, and marked attendance days.
4. Search Employee (Option 3): Searches employees using their Employee ID or name.
5. Update Employee Details (Option 4): Allows users to update employee names and departments.
6. Delete Employee (Option 5): Deletes an employee after confirmation.
7. Mark Attendance (Option 6): Checks employee ID, validates the date and attendance status, prevents duplicate entries, and saves the record.
8. Update Attendance (Option 7): Allows users to change an existing attendance status.
9. Individual Attendance Report (Option 8): Displays Present, Absent, Leave, Total Days, and Attendance Percentage for an employee.
10. Monthly Attendance Report (Option 9): Displays attendance records and statistics for a selected month.
11. Date-wise Attendance Report (Option 10): Displays attendance details of all employees for a selected date.
12. View All Attendance (Option 11): Displays all recorded employee attendance entries.
13. Attendance Dashboard (Option 12): Displays total employees, total attendance records, Present, Absent, Leave, overall attendance percentage, and individual employee summaries.
14. Exit (Option 13): Saves the data and closes the application safely.

6. Main Menu Options

Option| Function
1| Add Employee
2| View All Employees
3| Search Employee
4| Update Employee Details
5| Delete Employee
6| Mark Attendance
7| Update Attendance
8| Individual Attendance Report
9| Monthly Attendance Report
10| Date-wise Attendance Report
11| View All Attendance
12| Attendance Dashboard
13| Exit

7. Attendance Calculation

The system calculates attendance statistics using the following formulas.

Total Marked Days:

"Present Days + Absent Days + Leave Days"

Attendance Percentage:

"(Present Days / Total Marked Days) × 100"

If no attendance records are available, the system displays "0.00%".

8. Test Cases and Verification

The following test scenarios are designed to verify the application's functionality:

1. Employee Addition: Check whether a new employee can be registered successfully.
2. Employee ID Generation: Verify that unique sequential IDs are generated.
3. Employee Search: Check searching by Employee ID and employee name.
4. Employee Update: Verify that employee names and departments can be updated.
5. Employee Deletion: Check employee deletion with confirmation.
6. Invalid Employee ID: Verify that an incorrect Employee ID is rejected.
7. Invalid Date: Check whether incorrect date formats are rejected.
8. Invalid Attendance Status: Verify that statuses other than "P", "A", and "L" are rejected.
9. Duplicate Attendance: Check that duplicate attendance entries are prevented.
10. Attendance Update: Verify that an existing attendance record can be updated.
11. Individual Report: Check attendance calculations for an individual employee.
12. Monthly Report: Verify monthly attendance records and statistics.
13. Date-wise Report: Check attendance information for a selected date.
14. All Attendance: Verify that all attendance entries are displayed correctly.
15. Dashboard: Check total employee and attendance statistics.
16. Automatic File Creation: Verify automatic TXT and CSV file creation.
17. Data Persistence: Check whether saved information remains available after restarting the application.
18. Old Data Compatibility: Verify loading of previous three-field TXT records.

The verification script "verify_test_cases.py" can be used to test the application. Actual test results should be recorded after running the verification script.

9. Automatic File Management

The system uses automatic file management to maintain employee and attendance information.

- "attendance.txt" stores employee details and attendance records.
- "attendance.csv" stores attendance information in spreadsheet format.
- "attendance.txt" is saved using a temporary file before replacing the original file.
- The CSV file is automatically refreshed when the application starts.
- Both files are updated after successful employee or attendance operations.

This approach helps maintain organized and persistent data storage.

10. Project Files

1. "employee_attendance.py" — Main Python application.
2. "attendance.txt" — Stores employee and attendance records.
3. "attendance.csv" — Automatically generated CSV file.
4. "README.md" — Project overview and usage instructions.
5. "Project_Report.md" — Detailed project documentation.
6. "verify_test_cases.py" — Project testing and verification.
7. "run_verification.bat" — Runs the verification script.
8. "start_project.bat" — Starts the attendance application.

11. Technologies Used

- Python 3
- CSV Module
- OS Module
- Datetime Module
- File Handling
- Lists and Dictionaries
- Functions
- Loops and Conditional Statements
- Exception Handling

12. Conclusion

The Employee Attendance Management System is a Python-based console application developed to simplify employee management and attendance tracking.

The system provides employee registration, searching, updating, deletion, attendance marking, attendance updating, multiple attendance reports, and dashboard statistics.

It also provides automatic TXT and CSV file management, input validation, duplicate prevention, and persistent data storage.

This project demonstrates the practical implementation of Python programming concepts, including functions, lists, dictionaries, file handling, exception handling, and modular programming.

The project helps improve understanding of real-world problem-solving through Python programming.