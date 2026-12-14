
from datetime import datetime
import os
import csv

# ==================================================
# EMPLOYEE ATTENDANCE MANAGEMENT SYSTEM
# ==================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "attendance.txt")
CSV_FILE = os.path.join(BASE_DIR, "attendance.csv")

VALID_STATUSES = ("P", "A", "L")


# ==================================================
# 1. DATE VALIDATION
# ==================================================

def is_valid_date(date_str):
    try:
        return (
            datetime.strptime(date_str, "%Y-%m-%d").strftime("%Y-%m-%d")
            == date_str
        )
    except (ValueError, TypeError):
        return False


# ==================================================
# 2. LOAD DATA
# ==================================================

def load_data(filename=DATA_FILE):
    employees = []
    seen_ids = set()

    if not os.path.exists(filename):
        return employees

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                if len(parts) == 3:
                    emp_id, name, record_data = parts
                    department = "Not Assigned"

                elif len(parts) == 4:
                    emp_id, name, department, record_data = parts

                else:
                    continue

                emp_id = emp_id.strip().upper()
                name = name.strip()
                department = department.strip()

                if not emp_id or not name or emp_id in seen_ids:
                    continue

                records = {}

                if record_data.strip():
                    for entry in record_data.split(","):
                        if ":" not in entry:
                            continue

                        date_str, status = entry.split(":", 1)
                        date_str = date_str.strip()
                        status = status.strip().upper()

                        if (
                            is_valid_date(date_str)
                            and status in VALID_STATUSES
                        ):
                            records[date_str] = status

                employees.append({
                    "id": emp_id,
                    "name": name,
                    "department": department or "Not Assigned",
                    "records": records
                })

                seen_ids.add(emp_id)

    except (OSError, UnicodeError) as error:
        print("Data loading error:", error)

    return employees


# ==================================================
# 3. WRITE CSV DATA
# ==================================================

def write_csv_file(filename, employees):
    with open(
        filename, "w", newline="", encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Employee ID",
            "Employee Name",
            "Department",
            "Date",
            "Status"
        ])

        for emp in employees:
            if not emp["records"]:
                writer.writerow([
                    emp["id"],
                    emp["name"],
                    emp["department"],
                    "",
                    ""
                ])
            else:
                for date in sorted(emp["records"]):
                    writer.writerow([
                        emp["id"],
                        emp["name"],
                        emp["department"],
                        date,
                        emp["records"][date]
                    ])


# ==================================================
# 4. EXPORT DATA TO CSV
# ==================================================

def export_to_csv(employees):
    temp_file = CSV_FILE + ".tmp"

    try:
        write_csv_file(temp_file, employees)
        os.replace(temp_file, CSV_FILE)
        return True

    except (OSError, csv.Error) as error:
        print("CSV saving error:", error)

        try:
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except OSError:
            pass

        return False


# ==================================================
# 5. SAVE DATA
# ==================================================

def save_data(employees):
    txt_temp = DATA_FILE + ".tmp"
    csv_temp = CSV_FILE + ".tmp"

    old_txt_exists = os.path.exists(DATA_FILE)

    try:
        old_txt = (
            open(DATA_FILE, "rb").read()
            if old_txt_exists else None
        )

        # Prepare TXT file
        with open(txt_temp, "w", encoding="utf-8") as file:
            for emp in employees:
                records = ",".join(
                    f"{date}:{emp['records'][date]}"
                    for date in sorted(emp["records"])
                )

                file.write(
                    f"{emp['id']}|{emp['name']}|"
                    f"{emp['department']}|{records}\n"
                )

        # Prepare CSV file
        write_csv_file(csv_temp, employees)

        # Replace TXT file
        os.replace(txt_temp, DATA_FILE)

        try:
            # Replace CSV file
            os.replace(csv_temp, CSV_FILE)

        except OSError:
            # Restore previous TXT file if CSV replacement fails
            if old_txt_exists:
                restore_temp = DATA_FILE + ".restore"

                try:
                    with open(restore_temp, "wb") as file:
                        file.write(old_txt)

                    os.replace(restore_temp, DATA_FILE)

                finally:
                    if os.path.exists(restore_temp):
                        os.remove(restore_temp)

            elif os.path.exists(DATA_FILE):
                os.remove(DATA_FILE)

            raise

        return True

    except (OSError, csv.Error) as error:
        print("Data saving error:", error)
        return False

    finally:
        for temp_file in (txt_temp, csv_temp):
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except OSError:
                pass


# ==================================================
# 6. GENERATE EMPLOYEE ID
# ==================================================

def generate_employee_id(employees):
    max_num = 100

    for emp in employees:
        emp_id = emp["id"]

        if emp_id.startswith("E") and emp_id[1:].isdigit():
            max_num = max(max_num, int(emp_id[1:]))

    return f"E{max_num + 1}"


# ==================================================
# 7. FIND EMPLOYEE
# ==================================================

def find_employee(employees, emp_id):
    target = emp_id.strip().upper()

    for emp in employees:
        if emp["id"].upper() == target:
            return emp

    return None


# ==================================================
# 8. VALIDATE TEXT
# ==================================================

def valid_text(value):
    return (
        bool(value)
        and not any(char in value for char in "|,\n\r")
    )


# ==================================================
# 9. SEARCH EMPLOYEE
# ==================================================

def search_employee(employees):
    query = input("Enter Employee ID or Name: ").strip()

    results = [
        emp for emp in employees
        if query.lower() == emp["id"].lower()
        or query.lower() in emp["name"].lower()
    ]

    if not results:
        print("Employee not found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for emp in results:
        print(
            f"{emp['id']} | {emp['name']} | "
            f"{emp['department']}"
        )


# ==================================================
# 10. ADD EMPLOYEE
# ==================================================

def add_employee(employees):
    name = input("Enter employee name: ").strip()
    department = input("Enter department: ").strip()

    if not valid_text(name) or not valid_text(department):
        print("Invalid name or department.")
        return

    emp_id = generate_employee_id(employees)

    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "records": {}
    }

    employees.append(employee)

    if save_data(employees):
        print("Employee Added Successfully!")
        print("Employee ID:", emp_id)
        print("Employee Name:", name)
        print("Department:", department)
    else:
        employees.remove(employee)


# ==================================================
# 11. VIEW ALL EMPLOYEES
# ==================================================

def view_all_employees(employees):
    if not employees:
        print("No employees found.")
        return

    print("\n========== ALL EMPLOYEES ==========")

    for emp in employees:
        print(
            f"{emp['id']} | {emp['name']} | "
            f"{emp['department']} | "
            f"Marked Days: {len(emp['records'])}"
        )


# ==================================================
# 12. UPDATE EMPLOYEE DETAILS
# ==================================================

def update_employee(employees):
    emp_id = input("Enter Employee ID: ")
    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    new_name = input("Enter new name: ").strip()
    new_department = input("Enter new department: ").strip()

    if not valid_text(new_name) or not valid_text(new_department):
        print("Invalid name or department.")
        return

    old_name = emp["name"]
    old_department = emp["department"]

    emp["name"] = new_name
    emp["department"] = new_department

    if save_data(employees):
        print("Employee details updated successfully!")
    else:
        emp["name"] = old_name
        emp["department"] = old_department


# ==================================================
# 13. DELETE EMPLOYEE
# ==================================================

def delete_employee(employees):
    emp_id = input("Enter Employee ID: ")
    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    confirm = input(
        f"Delete {emp['name']}? (Y/N): "
    ).strip().upper()

    if confirm != "Y":
        print("Deletion cancelled.")
        return

    index = employees.index(emp)
    employees.remove(emp)

    if save_data(employees):
        print("Employee deleted successfully!")
    else:
        employees.insert(index, emp)


# ==================================================
# 14. STATUS VALIDATION
# ==================================================

def is_valid_status(status):
    return status in VALID_STATUSES


# ==================================================
# 15. MARK ATTENDANCE
# ==================================================

def mark_attendance(employees):
    emp_id = input("Enter Employee ID: ")
    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    date_str = input("Enter Date (YYYY-MM-DD): ").strip()
    status = input("Enter Status (P/A/L): ").strip().upper()

    if not is_valid_date(date_str):
        print("Invalid date. Use YYYY-MM-DD.")
        return

    if not is_valid_status(status):
        print("Invalid status. Enter P, A or L.")
        return

    if date_str in emp["records"]:
        print("Attendance already marked for this date.")
        return

    emp["records"][date_str] = status

    if save_data(employees):
        print("Attendance Marked Successfully!")
    else:
        del emp["records"][date_str]


# ==================================================
# 16. UPDATE ATTENDANCE
# ==================================================

def update_attendance(employees):
    emp_id = input("Enter Employee ID: ")
    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    date_str = input("Enter Date (YYYY-MM-DD): ").strip()

    if not is_valid_date(date_str):
        print("Invalid date format.")
        return

    if date_str not in emp["records"]:
        print("Attendance record not found.")
        return

    new_status = input("Enter New Status (P/A/L): ").strip().upper()

    if not is_valid_status(new_status):
        print("Invalid status. Enter P, A or L.")
        return

    old_status = emp["records"][date_str]
    emp["records"][date_str] = new_status

    if save_data(employees):
        print("Attendance updated successfully!")
    else:
        emp["records"][date_str] = old_status


# ==================================================
# 17. CALCULATE ATTENDANCE
# ==================================================

def calculate_attendance(emp):
    records = emp["records"]

    present = sum(s == "P" for s in records.values())
    absent = sum(s == "A" for s in records.values())
    leave = sum(s == "L" for s in records.values())

    total = len(records)

    percentage = present / total * 100 if total else 0

    return present, absent, leave, total, percentage


# ==================================================
# 18. INDIVIDUAL ATTENDANCE REPORT
# ==================================================

def show_report(employees):
    emp_id = input("Enter Employee ID: ")
    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    present, absent, leave, total, percentage = (
        calculate_attendance(emp)
    )

    print("\n========== ATTENDANCE REPORT ==========")
    print("Employee ID:", emp["id"])
    print("Employee Name:", emp["name"])
    print("Department:", emp["department"])
    print("Present Days:", present)
    print("Absent Days:", absent)
    print("Leave Days:", leave)
    print("Total Marked Days:", total)
    print(f"Attendance: {percentage:.2f}%")
    print("=======================================")


# ==================================================
# 19. MONTHLY ATTENDANCE REPORT
# ==================================================

def monthly_report(employees):
    emp_id = input("Enter Employee ID: ")
    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    month = input("Enter Month (YYYY-MM): ").strip()

    try:
        parsed = datetime.strptime(month, "%Y-%m")

        if parsed.strftime("%Y-%m") != month:
            raise ValueError

    except (ValueError, TypeError):
        print("Invalid month format.")
        return

    records = {
        date: status
        for date, status in emp["records"].items()
        if date.startswith(month + "-")
    }

    present = sum(s == "P" for s in records.values())
    absent = sum(s == "A" for s in records.values())
    leave = sum(s == "L" for s in records.values())
    total = len(records)

    percentage = present / total * 100 if total else 0

    print("\n========== MONTHLY REPORT ==========")
    print("Employee:", emp["name"])
    print("Month:", month)
    print("Present:", present)
    print("Absent:", absent)
    print("Leave:", leave)
    print("Total:", total)
    print(f"Attendance: {percentage:.2f}%")
    print("====================================")


# ==================================================
# 20. DATE-WISE ATTENDANCE REPORT
# ==================================================

def date_wise_report(employees):
    date_str = input("Enter Date (YYYY-MM-DD): ").strip()

    if not is_valid_date(date_str):
        print("Invalid date format.")
        return

    print("\n========== DATE-WISE REPORT ==========")

    found = False

    for emp in employees:
        if date_str in emp["records"]:
            found = True

            print(
                emp["id"], "|",
                emp["name"], "|",
                emp["department"], "|",
                emp["records"][date_str]
            )

    if not found:
        print("No attendance records found.")

    print("======================================")


# ==================================================
# 21. VIEW ALL ATTENDANCE
# ==================================================

def view_all_attendance(employees):
    print("\n========== ALL ATTENDANCE ==========")

    found = False

    for emp in employees:
        for date in sorted(emp["records"]):
            found = True

            print(
                emp["id"], "|",
                emp["name"], "|",
                date, "|",
                emp["records"][date]
            )

    if not found:
        print("No attendance records found.")

    print("====================================")


# ==================================================
# 22. ATTENDANCE DASHBOARD
# ==================================================

def attendance_dashboard(employees):
    total_employees = len(employees)
    total_present = 0
    total_absent = 0
    total_leave = 0
    total_records = 0

    for emp in employees:
        present, absent, leave, total, percentage = (
            calculate_attendance(emp)
        )

        total_present += present
        total_absent += absent
        total_leave += leave
        total_records += total

    percentage = (
        total_present / total_records * 100
        if total_records else 0
    )

    print("\n========== ATTENDANCE DASHBOARD ==========")
    print("Total Employees:", total_employees)
    print("Total Present:", total_present)
    print("Total Absent:", total_absent)
    print("Total Leave:", total_leave)
    print("Total Records:", total_records)
    print(f"Overall Attendance: {percentage:.2f}%")
    print("==========================================")


# ==================================================
# 23. DISPLAY MENU
# ==================================================

def display_menu():
    print("\n===== EMPLOYEE ATTENDANCE SYSTEM =====")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee Details")
    print("5. Delete Employee")
    print("6. Mark Attendance")
    print("7. Update Attendance")
    print("8. Individual Attendance Report")
    print("9. Monthly Attendance Report")
    print("10. Date-wise Attendance Report")
    print("11. View All Attendance")
    print("12. Attendance Dashboard")
    print("13. Exit")


# ==================================================
# 24. MAIN FUNCTION
# ==================================================

def main():
    employees = load_data()

    if not os.path.exists(DATA_FILE):
        if not save_data(employees):
            print("Warning: Initial data files could not be created.")
    elif not export_to_csv(employees):
        print("Warning: CSV file could not be updated.")

    print("Attendance System Started Successfully!")

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-13): ").strip()

            if choice == "1":
                add_employee(employees)

            elif choice == "2":
                view_all_employees(employees)

            elif choice == "3":
                search_employee(employees)

            elif choice == "4":
                update_employee(employees)

            elif choice == "5":
                delete_employee(employees)

            elif choice == "6":
                mark_attendance(employees)

            elif choice == "7":
                update_attendance(employees)

            elif choice == "8":
                show_report(employees)

            elif choice == "9":
                monthly_report(employees)

            elif choice == "10":
                date_wise_report(employees)

            elif choice == "11":
                view_all_attendance(employees)

            elif choice == "12":
                attendance_dashboard(employees)

            elif choice == "13":
                if save_data(employees):
                    print("\nData saved successfully!")
                    print("TXT and CSV files updated.")
                else:
                    print("\nWarning: Data could not be saved.")

                print("Goodbye!")
                break

            else:
                print("Invalid choice. Enter 1 to 13.")

        except (EOFError, KeyboardInterrupt):
            if save_data(employees):
                print("\nData saved successfully!")
            else:
                print("\nWarning: Data could not be saved.")

            print("Exiting Attendance System.")
            break


# ==================================================
# 25. PROGRAM START
# ==================================================

if __name__ == "__main__":
    main()
