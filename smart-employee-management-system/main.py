
import streamlit as st
import pandas as pd
from datetime import date
from database import connect_db

# reuse CLI helpers
from employees_leave_managment.leave import login as leave_login
from employees_attendence_system.attendence import get_attendance, add_attendance
from employees_salary_managment_system.salary import get_salary

st.set_page_config(page_title="Employee Management System", page_icon="👥", layout="wide")



st.markdown("""
<style>

/* ==========================
   GLOBAL THEME
========================== */

.stApp {
    background: #0f0f17;
    color: #ffffff;
}

/* Main Content */
.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* ==========================
   HEADER
========================== */

.header {
    background: linear-gradient(
        135deg,
        #4c1d95 0%,
        #6d28d9 50%,
        #7c3aed 100%
    );
    padding: 25px;
    border-radius: 16px;
    margin-bottom: 25px;
    box-shadow: 0px 8px 25px rgba(124, 58, 237, 0.35);
    border: 1px solid rgba(255,255,255,0.08);
}

/* ==========================
   CARDS
========================== */

.card {
    background: #171726;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #2d2d44;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.35);
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-3px);
    border-color: #7c3aed;
    box-shadow: 0px 10px 25px rgba(124,58,237,0.25);
}

/* ==========================
   METRIC CARDS
========================== */

div[data-testid="metric-container"] {
    background: #171726;
    border: 1px solid #2d2d44;
    padding: 18px;
    border-radius: 16px;
    box-shadow: 0px 4px 14px rgba(0,0,0,0.3);
}

div[data-testid="metric-container"]:hover {
    border-color: #7c3aed;
}

[data-testid="stMetricValue"] {
    color: #a855f7;
    font-size: 30px;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: #d1d5db;
}

/* ==========================
   SIDEBAR
========================== */

section[data-testid="stSidebar"] {
    background: #12121d;
    border-right: 1px solid #2d2d44;
}

.user-info {
    background: linear-gradient(
        135deg,
        #4c1d95,
        #7c3aed
    );
    padding: 15px;
    border-radius: 12px;
    color: white;
    text-align: center;
    margin-bottom: 15px;
}

/* ==========================
   BUTTONS
========================== */

.stButton > button {
    background: linear-gradient(
        135deg,
        #6d28d9,
        #9333ea
    );
    color: white;
    border: none;
    border-radius: 10px;
    height: 45px;
    font-weight: 600;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(
        135deg,
        #7c3aed,
        #a855f7
    );
    transform: translateY(-2px);
}

/* ==========================
   DATAFRAMES
========================== */

[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #2d2d44;
}

/* ==========================
   INPUT BOXES
========================== */

.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background: #171726;
    color: white;
    border: 1px solid #2d2d44;
}

/* ==========================
   TABS
========================== */

.stTabs [data-baseweb="tab"] {
    color: #d1d5db;
}

.stTabs [aria-selected="true"] {
    color: #a855f7;
}

/* ==========================
   SCROLLBAR
========================== */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #6d28d9;
    border-radius: 20px;
}

</style>
""", unsafe_allow_html=True)

# --- DB connection (cached resource) ---
@st.cache_resource
def get_connection():
    return connect_db()


def run_query_df(cursor, query, params=None):
    cursor.execute(query, params or ())
    cols = [d[0] for d in cursor.description] if cursor.description else []
    rows = cursor.fetchall()
    if not rows:
        # return empty dataframe with expected columns if we have them
        return pd.DataFrame(columns=cols)
    return pd.DataFrame(rows, columns=cols)


def get_role(cursor, emp_id):
    cursor.execute("SELECT role FROM employees WHERE emp_id = %s", (emp_id,))
    r = cursor.fetchone()
    return r[0] if r else "employee"


# --- session state ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.emp_id = None
    st.session_state.emp_name = None
    st.session_state.role = None

# open DB connection
try:
    conn = get_connection()
    cursor = conn.cursor()
except Exception as e:
    st.error(f"Could not connect to DB: {e}")
    st.stop()


# LOGIN
if not st.session_state.logged_in:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🔐 Login")
    with st.form("login"):
        name = st.text_input("Employee name")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")
    if submitted:
        if not (name and password):
            st.warning("Please enter both name and password")
        else:
            try:
                emp_id = leave_login(cursor, name, password)
                if not emp_id:
                    st.error("Invalid credentials")
                else:
                    st.session_state.logged_in = True
                    st.session_state.emp_id = emp_id
                    st.session_state.emp_name = name
                    st.session_state.role = get_role(cursor, emp_id)
                    st.success(f"Welcome, {name}")
                    st.experimental_rerun()
            except Exception as e:
                st.error(f"Login error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()  # stop further rendering until logged in

# logged in UI
emp_id = st.session_state.emp_id
role = st.session_state.role or "employee"
st.sidebar.markdown(f"**User:** {st.session_state.emp_name}  \n**Role:** {role}")

if st.sidebar.button("Switch user"):
    st.session_state.logged_in = False
    st.session_state.emp_id = None
    st.session_state.emp_name = None
    st.session_state.role = None
    # Safely request a rerun. Some Streamlit builds don't expose experimental_rerun.
    if hasattr(st, "experimental_rerun"):
        st.experimental_rerun()
    else:
        # Fallback: toggle a small session-state flag to trigger a rerun
     st.session_state["_rerun_trigger"] = not st.session_state.get("_rerun_trigger", False)
# NAV
if role == "admin":
    page = st.sidebar.selectbox("Admin Menu", ["Dashboard", "Employees", "Attendance", "Leaves", "Payroll"])
else:
    page = st.sidebar.selectbox("Menu", ["My Dashboard", "My Attendance", "My Leaves", "My Payroll"])

# ---------- ADMIN PAGES ----------
if role == "admin" and page == "Dashboard":
    st.header("📊 Admin Dashboard")
    # KPIs
    total_df = run_query_df(cursor, "SELECT COUNT(*) AS total FROM employees")
    present_df = run_query_df(cursor, "SELECT COUNT(*) AS total FROM employees_attendence WHERE date=%s AND status='Present'", (str(date.today()),))
    pending_df = run_query_df(cursor, "SELECT COUNT(*) AS total FROM leave_requests WHERE status='Pending'")
    payroll_df = run_query_df(cursor, "SELECT SUM(final_salary) AS total FROM payroll")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total employees", int(total_df.iloc[0]["total"]) if not total_df.empty else 0)
    c2.metric("Present today", int(present_df.iloc[0]["total"]) if not present_df.empty else 0)
    c3.metric("Pending leaves", int(pending_df.iloc[0]["total"]) if not pending_df.empty else 0)
    total_pay = payroll_df.iloc[0]["total"] if (not payroll_df.empty and payroll_df.iloc[0]["total"] is not None) else 0
    c4.metric("Payroll total", f"₹{int(total_pay):,}")

    st.divider()
    # charts
    dept_df = run_query_df(cursor, "SELECT dep_id, COUNT(*) AS employees FROM employees GROUP BY dep_id")
    if not dept_df.empty:
        st.subheader("Department distribution")
        st.bar_chart(dept_df.set_index("dep_id"))
    else:
        st.info("No department data")

    salary_df = run_query_df(cursor, "SELECT emp_name, salary FROM employees ORDER BY salary DESC LIMIT 50")
    if not salary_df.empty:
        st.subheader("Top salaries")
        st.bar_chart(salary_df.set_index("emp_name"))
    st.divider()

    st.subheader("Recent leave requests")
    leave_df = run_query_df(cursor, "SELECT * FROM leave_requests ORDER BY leave_id DESC LIMIT 10")
    st.dataframe(leave_df)

elif role == "admin" and page == "Employees":
    st.header("👥 Employees")
    tabs = st.tabs(["View", "Add", "Delete"])
    with tabs[0]:
        st.subheader("All employees")
        df = run_query_df(cursor, "SELECT emp_id, emp_name, dep_id, salary, hire_year, role FROM employees ORDER BY emp_id")
        st.dataframe(df, use_container_width=True)
    with tabs[1]:
        st.subheader("Add employee")
        with st.form("add_emp"):
            name = st.text_input("Name")
            dep_id = st.number_input("Department id", min_value=0, step=1)
            salary = st.number_input("Salary", min_value=0, step=1)
            hire_year = st.number_input("Hire year", min_value=1900, max_value=2100, value=date.today().year)
            password = st.text_input("Password", type="password")
            role_sel = st.selectbox("Role", ["employee", "admin"])
            ok = st.form_submit_button("Add")
        if ok:
            try:
                cursor.execute(
                    "INSERT INTO employees (emp_name, dep_id, salary, hire_year, password, role) VALUES (%s,%s,%s,%s,%s,%s)",
                    (name, int(dep_id), int(salary), int(hire_year), password, role_sel)
                )
                conn.commit()
                st.success("Employee added")
            except Exception as e:
                st.error(f"Error: {e}")
    with tabs[2]:
        st.subheader("Delete employee")
        to_del = st.number_input("Employee ID to delete", min_value=1, step=1)
        if st.button("Delete employee"):
            try:
                cursor.execute("DELETE FROM employees WHERE emp_id = %s", (int(to_del),))
                conn.commit()
                st.success("Deleted")
            except Exception as e:
                st.error(f"Error: {e}")

elif role == "admin" and page == "Attendance":
    st.header("📅 Attendance (all)")
    df = run_query_df(cursor, "SELECT emp_id, date, status, attendence FROM employees_attendence ORDER BY date DESC LIMIT 500")
    st.dataframe(df, use_container_width=True)

elif role == "admin" and page == "Leaves":
    st.header("🏖 Leave requests")
    df = run_query_df(cursor, "SELECT leave_id, emp_id, start_date, end_date, status FROM leave_requests ORDER BY leave_id DESC")
    st.dataframe(df, use_container_width=True)

elif role == "admin" and page == "Payroll":
    st.header("💰 Payroll")
    df = run_query_df(cursor, "SELECT payroll_id, emp_id, payroll_month, present_days, bonus, deductions, final_salary FROM payroll ORDER BY payroll_id DESC")
    st.dataframe(df, use_container_width=True)

# ---------- EMPLOYEE PAGES ----------
elif role != "admin" and page == "My Dashboard":
    st.header(f"Welcome, {st.session_state.emp_name}")
    st.subheader("My quick stats")
    att = run_query_df(cursor, "SELECT COUNT(*) AS total FROM employees_attendence WHERE emp_id = %s", (emp_id,))
    leaves = run_query_df(cursor, "SELECT COUNT(*) AS total FROM leave_requests WHERE emp_id = %s", (emp_id,))
    salary = run_query_df(cursor, "SELECT final_salary FROM payroll WHERE emp_id = %s ORDER BY payroll_id DESC LIMIT 1", (emp_id,))
    c1, c2, c3 = st.columns(3)
    c1.metric("Attendance records", int(att.iloc[0]["total"]) if not att.empty else 0)
    c2.metric("Leave requests", int(leaves.iloc[0]["total"]) if not leaves.empty else 0)
    c3.metric("Latest salary", f"₹{int(salary.iloc[0]['final_salary']) if not salary.empty else 0}")

elif role != "admin" and page == "My Attendance":
    st.header("📅 My Attendance")
    df = run_query_df(cursor, "SELECT emp_id, date, status, attendence FROM employees_attendence WHERE emp_id = %s ORDER BY date DESC", (emp_id,))
    st.dataframe(df, use_container_width=True)
    if st.button("Mark today's attendance"):
        try:
            add_attendance(cursor, conn, emp_id)
            st.success("Marked attendance")
            st.experimental_rerun()
        except Exception as e:
            st.error(f"Error: {e}")

elif role != "admin" and page == "My Leaves":
    st.header("🏖 My leaves")
    df = run_query_df(cursor, "SELECT leave_id, emp_id, start_date, end_date, status FROM leave_requests WHERE emp_id = %s ORDER BY leave_id DESC", (emp_id,))
    st.dataframe(df, use_container_width=True)
    with st.form("apply_leave"):
        start = st.date_input("Start date")
        end = st.date_input("End date")
        submitted = st.form_submit_button("Apply")
    if submitted:
        try:
            cursor.execute("INSERT INTO leave_requests (emp_id, start_date, end_date, status) VALUES (%s,%s,%s,%s)",
                           (emp_id, str(start), str(end), "Pending"))
            conn.commit()
            st.success("Applied for leave")
            st.experimental_rerun()
        except Exception as e:
            st.error(f"Error: {e}")

elif role != "admin" and page == "My Payroll":
    st.header("💰 My payroll")
    rows = run_query_df(cursor, "SELECT payroll_id, emp_id, payroll_month, present_days, bonus, deductions, final_salary FROM payroll WHERE emp_id = %s ORDER BY payroll_id DESC", (emp_id,))
    if rows.empty:
        st.info("No payroll records")
    else:
        st.dataframe(rows, use_container_width=True)

# Footer / close
st.divider()
if st.sidebar.button("Close DB connection"):
    try:
        cursor.close()
        conn.close()
        st.success("Closed DB connection")
    except Exception as e:
        st.error(f"Error closing connection: {e}")