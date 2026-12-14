from datetime import datetime
import os
import csv

# ==========================================
# EMPLOYEE ATTENDANCE MANAGEMENT SYSTEM
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "attendance.txt")
CSV_FILE = os.path.join(BASE_DIR, "attendance.csv")

VALID_STATUSES = ("P", "A", "L")


# ==========================================
# 1. LOAD DATA
# ==========================================

def load_data(filename=DATA_FILE):
    employees = []

    if not os.path.exists(filename):
        return employees

    with open(filename, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()

            if not line:
                continue

            parts = line.split("|", 2)

            if len(parts) < 2:
                continue

            emp_id = parts[0].strip()
            name = parts[1].strip()
            records = {}

            if len(parts) == 3 and parts[2].strip():
                for entry in parts[2].split(","):
                    if ":" in entry:
                        date_str, status = entry.split(":", 1)
                        records[date_str.strip()] = status.strip()

            employees.append({
                "id": emp_id,
                "name": name,
                "records": records
            })

    return employees


# ==========================================
# 2. SAVE DATA IN TXT AND CSV
# ==========================================

def save_data(employees):

    # Save in TXT file
    with open(DATA_FILE, "w", encoding="utf-8") as file:

        for emp in employees:
            sorted_dates = sorted(emp["records"].keys())

            record_str = ",".join(
                f"{date}:{emp['records'][date]}"
                for date in sorted_dates
            )

            file.write(
                f"{emp['id']}|{emp['name']}|{record_str}\n"
            )

    # Save in CSV file
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Employee ID",
            "Employee Name",
            "Date",
            "Status"
        ])

        for emp in employees:

            if not emp["records"]:
                writer.writerow([
                    emp["id"],
                    emp["name"],
                    "",
                    ""
                ])

            else:
                for date in sorted(emp["records"].keys()):
                    writer.writerow([
                        emp["id"],
                        emp["name"],
                        date,
                        emp["records"][date]
                    ])


# ==========================================
# 3. GENERATE EMPLOYEE ID
# ==========================================

def generate_employee_id(employees):

    max_num = 100

    for emp in employees:
        emp_id = emp["id"]

        if emp_id.startswith("E") and emp_id[1:].isdigit():
            max_num = max(max_num, int(emp_id[1:]))

    return f"E{max_num + 1}"


# ==========================================
# 4. FIND EMPLOYEE
# ==========================================

def find_employee(employees, emp_id):

    target_id = emp_id.strip().upper()

    for emp in employees:
        if emp["id"].upper() == target_id:
            return emp

    return None


# ==========================================
# 5. DATE VALIDATION
# ==========================================

def is_valid_date(date_str):

    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return len(date_str) == 10
    except ValueError:
        return False


# ==========================================
# 6. STATUS VALIDATION
# ==========================================

def is_valid_status(status):

    return status in VALID_STATUSES


# ==========================================
# 7. ADD EMPLOYEE
# ==========================================

def add_employee(employees, name):

    clean_name = name.strip().replace("|", " ")

    if not clean_name:
        print("Employee name cannot be empty.")
        return

    emp_id = generate_employee_id(employees)

    new_employee = {
        "id": emp_id,
        "name": clean_name,
        "records": {}
    }

    employees.append(new_employee)

    save_data(employees)

    print(f"Employee added successfully!")
    print(f"Employee ID: {emp_id}")
    print(f"Employee Name: {clean_name}")


# ==========================================
# 8. MARK ATTENDANCE
# ==========================================

def mark_attendance(employees, emp_id, date_str, status):

    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    clean_date = date_str.strip()
    clean_status = status.strip().upper()

    if not is_valid_date(clean_date):
        print("Invalid date. Use YYYY-MM-DD.")
        return

    if not is_valid_status(clean_status):
        print("Invalid status. Enter P, A or L.")
        return

    if clean_date in emp["records"]:
        print("Attendance already marked for this date.")
        return

    emp["records"][clean_date] = clean_status

    save_data(employees)

    print("Attendance marked successfully!")


# ==========================================
# 9. VIEW ATTENDANCE REPORT
# ==========================================

def show_report(employees, emp_id):

    emp = find_employee(employees, emp_id)

    if emp is None:
        print("Employee not found.")
        return

    records = emp["records"]

    present = sum(1 for s in records.values() if s == "P")
    absent = sum(1 for s in records.values() if s == "A")
    leave = sum(1 for s in records.values() if s == "L")

    total = len(records)

    print("\n========== ATTENDANCE REPORT ==========")
    print("Employee ID:", emp["id"])
    print("Employee Name:", emp["name"])
    print("Present Days:", present)
    print("Absent Days:", absent)
    print("Leave Days:", leave)

    if total == 0:
        print("Attendance: 0.00% (No records)")
    else:
        percentage = (present / total) * 100
        print(f"Attendance: {percentage:.2f}%")

    print("=======================================")


# ==========================================
# 10. VIEW ALL EMPLOYEES
# ==========================================

def view_all_employees(employees):

    if not employees:
        print("No employees found.")
        return

    print("\n========== ALL EMPLOYEES ==========")

    for emp in employees:
        print(
            f"{emp['id']} | {emp['name']} | "
            f"Marked Days: {len(emp['records'])}"
        )


# ==========================================
# 11. DISPLAY MENU
# ==========================================

def display_menu():

    print("\n===== EMPLOYEE ATTENDANCE SYSTEM =====")
    print("1. Add Employee")
    print("2. Mark Attendance")
    print("3. View Attendance Report")
    print("4. View All Employees")
    print("5. Exit")


# ==========================================
# 12. MAIN FUNCTION
# ==========================================

def main():

    employees = load_data()

    # Automatically create both files at startup
    save_data(employees)

    print("Attendance System Started Successfully!")

    while True:

        display_menu()

        try:
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":

                name = input("Enter employee name: ")
                add_employee(employees, name)

            elif choice == "2":

                emp_id = input("Enter Employee ID: ")
                date_str = input("Enter Date (YYYY-MM-DD): ")
                status = input("Enter Status (P/A/L): ")

                mark_attendance(
                    employees,
                    emp_id,
                    date_str,
                    status
                )

            elif choice == "3":

                emp_id = input("Enter Employee ID: ")
                show_report(employees, emp_id)

            elif choice == "4":

                view_all_employees(employees)

            elif choice == "5":

                save_data(employees)

                print("\nData saved successfully!")
                print("TXT and CSV files updated.")
                print("Goodbye!")

                break

            else:
                print("Invalid choice. Enter 1 to 5.")

        except (EOFError, KeyboardInterrupt):
            save_data(employees)
            print("\nData saved successfully!")
            print("Exiting Attendance System.")
            break


# ==========================================
# 13. PROGRAM START
# ==========================================

if __name__ == "__main__":
    main()
