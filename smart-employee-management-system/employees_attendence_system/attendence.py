

import mysql.connector
from database import connect_db

def get_attendance(cursor, emp_id):
    """Fetch all attendance records for an employee."""
    query = """
    SELECT emp_id, date, status, attendence
    FROM employees_attendence
    WHERE emp_id = %s
    ORDER BY date DESC
    """
    cursor.execute(query, (emp_id,))
    return cursor.fetchall()

def add_attendance(cursor, con, emp_id):
    """Mark attendance for an employee."""
    from datetime import date
    query = """
    INSERT INTO employees_attendence (emp_id, date, status, attendence)
    VALUES (%s, %s, %s, %s)
    """
    today = date.today()
    cursor.execute(query, (emp_id, str(today), "Present", 1))
    con.commit()
    print("✅ Attendance marked successfully")

def attendence_menu(cursor, con, emp_id):
    """Interactive menu for employee attendance system."""
    while True:
        print("\n" + "="*40)
        print("1. View attendance records")
        print("2. Mark attendance")
        print("3. Exit")
        print("="*40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            attendance = get_attendance(cursor, emp_id)
            if not attendance:
                print("\n⚠️ No attendance records found")
            else:
                print(f"\n📋 Attendance Records for Employee {emp_id}:")
                print("Date\t\tStatus\t\tAttendence")
                print("-" * 50)
                for record in attendance:
                    print(f"{record[1]}\t{record[2]}\t\t{record[3]}")

        elif choice == "2":
            add_attendance(cursor, con, emp_id)
            attendance = get_attendance(cursor, emp_id)
            print("📊 Updated attendance records:")
            for record in attendance:
                print(record)

        elif choice == "3":
            print("\n👋 Thank you for using this program")
            break

        else:
            print("\n❌ Invalid choice. Please try again.")

def main():
    con = None
    cur = None
    try:
        con = connect_db()
        cur = con.cursor()
        print("✅ Connected to database")
        emp_id = int(input("Enter your employee ID: "))
        attendence_menu(cur, con, emp_id)
    except mysql.connector.Error as e:
        print(f"❌ Database Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        try:
            if cur:
                cur.close()
            if con and con.is_connected():
                con.close()
                print("✅ Database connection closed")
        except Exception as e:
            print(f"Error closing connection: {e}")

if __name__ == "__main__":
    main()