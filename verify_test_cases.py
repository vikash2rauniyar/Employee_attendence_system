
import os
import sys
import csv
import shutil
import tempfile
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_SCRIPT = os.path.join(SCRIPT_DIR, "employee_attendance.py")


def run_test():
    print("=" * 60)
    print(" EMPLOYEE ATTENDANCE SYSTEM - VERIFICATION ")
    print("=" * 60)

    if not os.path.exists(MAIN_SCRIPT):
        print("[FAIL] employee_attendance.py not found.")
        return False

    passed = 0
    failed = 0

    def check(description, condition):
        nonlocal passed, failed

        if condition:
            print("[PASS]", description)
            passed += 1
        else:
            print("[FAIL]", description)
            failed += 1

    with tempfile.TemporaryDirectory() as test_dir:

        test_script = os.path.join(
            test_dir, "employee_attendance.py"
        )

        shutil.copy2(MAIN_SCRIPT, test_script)

        data_file = os.path.join(test_dir, "attendance.txt")
        csv_file = os.path.join(test_dir, "attendance.csv")

        def run_app(inputs):
            return subprocess.run(
                [sys.executable, test_script],
                input="\n".join(inputs) + "\n",
                text=True,
                capture_output=True,
                encoding="utf-8",
                timeout=15
            )

        try:

            # Test 1: Startup and automatic files
            proc = run_app(["13"])

            check(
                "Program starts successfully",
                proc.returncode == 0
            )

            check(
                "TXT file created",
                os.path.exists(data_file)
            )

            check(
                "CSV file created",
                os.path.exists(csv_file)
            )

            # Test 2: Add employee
            proc = run_app([
                "1", "Aman", "Computer Science",
                "13"
            ])

            check(
                "Employee E101 added",
                "E101" in proc.stdout
                and "Aman" in proc.stdout
            )

            # Test 3: Add second employee
            proc = run_app([
                "1", "Rahul", "IT",
                "13"
            ])

            check(
                "Employee E102 generated",
                "E102" in proc.stdout
            )

            # Test 4: Search employee
            proc = run_app(["3", "Aman", "13"])

            check(
                "Search employee by name",
                "Aman" in proc.stdout
            )

            # Test 5: Update employee
            proc = run_app([
                "4", "E101",
                "Aman Kumar", "Computer Science",
                "13"
            ])

            check(
                "Employee details updated",
                "updated successfully" in proc.stdout.lower()
            )

            # Test 6: Invalid employee
            proc = run_app([
                "6", "E999",
                "2026-08-01", "P",
                "13"
            ])

            check(
                "Invalid employee rejected",
                "Employee not found" in proc.stdout
            )

            # Test 7: Invalid date
            proc = run_app([
                "6", "E101",
                "2026-13-45", "P",
                "13"
            ])

            check(
                "Invalid date rejected",
                "Invalid date" in proc.stdout
            )

            # Test 8: Invalid status
            proc = run_app([
                "6", "E101",
                "2026-08-01", "X",
                "13"
            ])

            check(
                "Invalid status rejected",
                "Invalid status" in proc.stdout
            )

            # Test 9: Mark attendance
            proc = run_app([
                "6", "E101",
                "2026-08-01", "P",
                "6", "E101",
                "2026-08-02", "P",
                "6", "E101",
                "2026-08-03", "A",
                "6", "E101",
                "2026-08-04", "L",
                "13"
            ])

            check(
                "Attendance marking",
                "Attendance Marked Successfully" in proc.stdout
            )

            # Test 10: Duplicate attendance
            proc = run_app([
                "6", "E101",
                "2026-08-02", "P",
                "13"
            ])

            check(
                "Duplicate attendance prevented",
                "already marked" in proc.stdout
            )

            # Test 11: Update attendance
            proc = run_app([
                "7", "E101",
                "2026-08-03", "P",
                "13"
            ])

            check(
                "Attendance updated",
                "updated successfully" in proc.stdout.lower()
            )

            # Test 12: Individual report
            proc = run_app(["8", "E101", "13"])

            check(
                "Individual attendance report",
                "ATTENDANCE REPORT" in proc.stdout
            )

            # Test 13: Monthly report
            proc = run_app(["9", "E101", "2026-08", "13"])

            check(
                "Monthly report",
                "MONTHLY REPORT" in proc.stdout
            )

            # Test 14: Date-wise report
            proc = run_app(["10", "2026-08-01", "13"])

            check(
                "Date-wise report",
                "DATE-WISE REPORT" in proc.stdout
            )

            # Test 15: All attendance
            proc = run_app(["11", "13"])

            check(
                "View all attendance",
                "ALL ATTENDANCE" in proc.stdout
            )

            # Test 16: Dashboard
            proc = run_app(["12", "13"])

            check(
                "Attendance dashboard",
                "ATTENDANCE DASHBOARD" in proc.stdout
            )

            # Test 17: TXT verification
            with open(data_file, encoding="utf-8") as file:
                content = file.read()

            check(
                "TXT data persistence",
                "E101|Aman Kumar|Computer Science|" in content
            )

            # Test 18: CSV verification
            with open(
                csv_file, newline="", encoding="utf-8-sig"
            ) as file:

                rows = list(csv.DictReader(file))

            check(
                "CSV contains employee data",
                any(
                    row["Employee ID"] == "E101"
                    and row["Employee Name"] == "Aman Kumar"
                    for row in rows
                )
            )

            # Test 19: Delete employee
            proc = run_app(["5", "E102", "Y", "13"])

            check(
                "Employee deletion",
                "deleted successfully" in proc.stdout.lower()
            )

            with open(data_file, encoding="utf-8") as file:
                content = file.read()

            check(
                "Deleted employee removed from TXT",
                "E102|" not in content
            )

            # Test 20: Old format compatibility
            with open(data_file, "w", encoding="utf-8") as file:
                file.write("E150|Old Employee|2026-08-01:P\n")

            proc = run_app(["2", "13"])

            check(
                "Old TXT format compatibility",
                "Old Employee" in proc.stdout
                and "Not Assigned" in proc.stdout
            )

        except (OSError, subprocess.SubprocessError) as error:
            print("[ERROR]", error)
            failed += 1

    print("\n" + "=" * 60)
    print(" VERIFICATION SUMMARY ")
    print("=" * 60)
    print("Passed Tests :", passed)
    print("Failed Tests :", failed)
    print("Total Tests  :", passed + failed)

    if failed == 0:
        print("\nALL TESTS PASSED!")
    else:
        print("\nSOME TESTS FAILED. CHECK THE CODE.")

    print("=" * 60)

    return failed == 0


if __name__ == "__main__":
    success = run_test()
    sys.exit(0 if success else 1)
