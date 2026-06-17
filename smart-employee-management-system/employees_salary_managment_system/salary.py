from database import connect_db

def get_salary(cursor, emp_id):
    """Fetch payroll info for an employee."""
    cursor.execute("SELECT * FROM payroll WHERE emp_id = %s", (emp_id,))
    return cursor.fetchall()

def salary_menu(cursor, emp_id):
    """View salary/payroll info."""
    print("=" * 40)
    print("  Welcome to Salary Management System")
    print("=" * 40)
    print("1. View your payroll")
    print("2. Exit")

    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            salary = get_salary(cursor, emp_id)
            if not salary:
                print("No salary record found.")
                continue

            print("\n📊 Your Payroll Information:")
            print("-" * 50)
            for row in salary:
                payroll_id = row[0]
                payroll_month = row[2]
                present_days = row[3]
                bonus = row[4]
                deductions = row[5]
                final_salary = row[6]

                print(f"Payroll ID: {payroll_id}")
                print(f"Month: {payroll_month}")
                print(f"Present Days: {present_days}")
                print(f"Bonus: ${bonus:.2f}")
                print(f"Deductions: ${deductions:.2f}")
                print(f"Final Salary: ${final_salary:.2f}")
                print("-" * 50)

        elif choice == "2":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")

def main():
    connection = connect_db()
    cursor = connection.cursor()
    try:
        emp_id = int(input("Enter employee ID: "))
        salary_menu(cursor, emp_id)
    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    main()