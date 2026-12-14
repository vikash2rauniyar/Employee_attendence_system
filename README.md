Employee Attendance Management System (PS No. 35)

University: Rungta International Skills University — School of Computer Science and Engineering
Program: B.Tech / CSE / First Sem / Section – J
Course: Programming Fundamentals and Logic Building Using Python ("RU-100-01-0021")
Language: Python 3

---

Problem Statement

Develop a console-based Employee Attendance Management System that allows users to manage employee details, record daily attendance, update attendance records, and generate different attendance reports.

The system supports three attendance statuses: Present ("P"), Absent ("A"), and Leave ("L").

All employee and attendance data is automatically stored in text and CSV files for persistent storage.

Features

- Automatic Employee ID Generation: Generates unique Employee IDs starting from "E101" ("E101", "E102", etc.).
- Employee Management: Add, view, search, update, and delete employee details.
- Department Management: Stores employee names and department information.
- Attendance Management: Mark and update daily attendance using "P", "A", or "L".
- Input Validation:
  - Validates employee names and department names.
  - Checks whether an Employee ID exists.
  - Validates dates in "YYYY-MM-DD" format.
  - Validates attendance status.
  - Prevents duplicate attendance entries for the same employee on the same date.
- Individual Attendance Report: Displays Present, Absent, Leave, Total Days, and Attendance Percentage.
- Monthly Attendance Report: Displays attendance records for a selected month.
- Date-wise Attendance Report: Displays attendance details of all employees for a selected date.
- View All Attendance: Displays all recorded attendance entries.
- Employee Search: Searches employees by ID or name.
- Attendance Dashboard: Displays total employees, attendance statistics, and individual employee summaries.
- Automatic TXT Storage: Saves employee and attendance records in "attendance.txt".
- Automatic CSV Export: Creates and updates "attendance.csv" automatically.
- Data Protection: Uses a temporary file while saving TXT data to reduce the risk of incomplete writes.
- Old Data Compatibility: Supports the previous three-field TXT format and loads it with the default department "Not Assigned".

Project Files

- "employee_attendance.py" — Main Python application.
- "attendance.txt" — Stores employee and attendance records.
- "attendance.csv" — Automatically generated attendance spreadsheet data.
- "README.md" — Project overview and usage instructions.
- "Project_Report.md" — Detailed project documentation and test report.
- "verify_test_cases.py" — Project testing and verification.
- "run_verification.bat" — Runs the verification script.
- "start_project.bat" — Starts the attendance system.

How to Run

1. Install Python 3 on your computer.

2. Open Command Prompt or PowerShell in the project folder.

3. Run the following command:
   
   python employee_attendance.py

4. Select an option from the menu (1 to 13).

5. Follow the instructions displayed on the screen.

Main Menu Options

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

Attendance Status

Status| Meaning
P| Present
A| Absent
L| Leave

Attendance Percentage Formula

Attendance Percentage is calculated using:

Attendance Percentage = (Present Days / Total Marked Days) × 100

If no attendance records are available, the attendance percentage is displayed as "0.00%".

Automatic File Management

The system automatically creates and updates:

- "attendance.txt" — Stores employee information and attendance records.
- "attendance.csv" — Stores employee details and attendance records in CSV format.

Both files are updated automatically whenever employee or attendance information is changed successfully.

The CSV file is also refreshed when the application starts.

Testing

The system includes a verification script named "verify_test_cases.py" for testing the application.

Important test scenarios include:

1. Adding a new employee.
2. Generating unique Employee IDs.
3. Searching employees by name or ID.
4. Updating employee details.
5. Deleting employees.
6. Validating incorrect dates.
7. Validating incorrect attendance statuses.
8. Preventing duplicate attendance entries.
9. Updating existing attendance.
10. Generating individual attendance reports.
11. Generating monthly attendance reports.
12. Generating date-wise attendance reports.
13. Checking the attendance dashboard.
14. Verifying automatic TXT and CSV file creation.
15. Checking data persistence after restarting the application.

Technologies Used

- Python 3
- CSV Module
- OS Module
- Datetime Module
- File Handling
- Lists and Dictionaries
- Functions and Conditional Statements
- Exception Handling

Conclusion

The Employee Attendance Management System is a Python-based console application designed to simplify employee and attendance management.

It provides employee management, attendance tracking, multiple reports, dashboard statistics, input validation, and automatic data storage using TXT and CSV files.

The project demonstrates practical applications of Python programming, functions, data structures, file handling, exception handling, and modular programming.