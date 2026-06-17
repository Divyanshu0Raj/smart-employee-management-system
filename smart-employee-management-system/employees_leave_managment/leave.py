
import mysql.connector
from database import connect_db

def apply_for_leaves(cursor, con, emp_id):
    """Apply for leave."""
    query = """
    INSERT INTO leave_requests
    (emp_id, start_date, end_date, status)
    VALUES (%s, %s, %s, %s)
    """

    start = input("Enter your starting leave date (YYYY-MM-DD): ")
    end = input("Enter your ending leave date (YYYY-MM-DD): ")

    values = (emp_id, start, end, "Pending")

    cursor.execute(query, values)
    con.commit()
    print("✅ Leave applied successfully")

def login(cursor, name, password):
    """Authenticate user and return emp_id."""
    query = """
    SELECT emp_id 
    FROM employees
    WHERE emp_name = %s AND password = %s
    """
    cursor.execute(query, (name, password))
    result = cursor.fetchone()
    return result[0] if result else None

def get_leaves(cursor, emp_id):
    """Fetch all leave requests for an employee."""
    query = """
    SELECT leave_id, emp_id, start_date, end_date, status
    FROM leave_requests
    WHERE emp_id = %s
    ORDER BY start_date DESC
    """
    cursor.execute(query, (emp_id,))
    return cursor.fetchall()

def leave_menu(cursor, con, emp_id):
    """Interactive menu for leave management."""
    while True:
        print("\n" + "="*40)
        print("1. View my leave requests")
        print("2. Apply for leave")
        print("3. Exit")
        print("="*40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            leaves = get_leaves(cursor, emp_id)
            if not leaves:
                print("\n⚠️ No leave requests found")
            else:
                print(f"\n📋 Leave Requests for Employee {emp_id}:")
                print("ID\tStart Date\tEnd Date\tStatus")
                print("-" * 50)
                for record in leaves:
                    print(f"{record[0]}\t{record[2]}\t{record[3]}\t{record[4]}")

        elif choice == "2":
            apply_for_leaves(cursor, con, emp_id)

        elif choice == "3":
            print("\n👋 Thank you for using this program")
            break

        else:
            print("\n❌ Invalid choice. Please try again.")

def main():
    connection = connect_db()
    cursor = connection.cursor()
    try:
        name = input("\nEnter employee name: ").strip()
        password = input("Enter employee password: ").strip()
        emp_id = login(cursor, name, password)
        if emp_id:
            leave_menu(cursor, connection, emp_id)
        else:
            print("Invalid credentials")
    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    main()