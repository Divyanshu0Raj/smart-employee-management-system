# 🏢 Smart Employee Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge\&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge\&logo=streamlit)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge\&logo=mysql)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

### A Modern Employee Management Platform Built with Streamlit & MySQL

Manage employees, attendance, payroll, and leave requests through a professional role-based dashboard.

</div>

---

## 📌 Overview

Smart Employee Management System is a full-stack HRMS (Human Resource Management System) developed using **Python, Streamlit, and MySQL**.

The application provides a centralized platform for administrators and employees to manage daily HR operations such as attendance tracking, payroll management, leave requests, employee records, and analytics.

The project was originally developed as a CLI-based system and later upgraded into a modern GUI dashboard using Streamlit.

---

## ✨ Features

### 👨‍💼 Admin Features

* Secure Login Authentication
* Employee Management

  * Add Employee
  * View Employee Records
  * Delete Employee
* Attendance Monitoring
* Leave Request Management
* Payroll Management
* Employee Analytics Dashboard
* Department-wise Statistics
* Search Employees
* Download Employee Data

### 👨‍💻 Employee Features

* Secure Login
* View Attendance Records
* Mark Attendance
* Apply for Leave
* View Leave Status
* View Payroll Information
* Personal Dashboard

---

## 📊 Dashboard Analytics

The dashboard provides real-time business insights including:

* Total Employees
* Employees Present Today
* Pending Leave Requests
* Payroll Summary
* Department Distribution
* Salary Distribution
* Attendance Analytics

---

## 🛠️ Tech Stack

| Technology | Purpose            |
| ---------- | ------------------ |
| Python     | Backend Logic      |
| Streamlit  | Frontend Dashboard |
| MySQL      | Database           |
| Pandas     | Data Processing    |
| SQL        | Data Management    |

---

## 🗄️ Database Schema

### Employees

| Column    | Type        |
| --------- | ----------- |
| emp_id    | INT (PK)    |
| emp_name  | VARCHAR(50) |
| dep_id    | INT         |
| salary    | INT         |
| hire_year | INT         |
| password  | VARCHAR(20) |
| role      | VARCHAR(20) |

### Attendance

| Column     | Type        |
| ---------- | ----------- |
| emp_id     | INT         |
| date       | DATE        |
| status     | VARCHAR(20) |
| attendence | INT         |

### Leave Requests

| Column     | Type        |
| ---------- | ----------- |
| leave_id   | INT (PK)    |
| emp_id     | INT         |
| start_date | DATE        |
| end_date   | DATE        |
| status     | VARCHAR(20) |

### Payroll

| Column        | Type        |
| ------------- | ----------- |
| payroll_id    | INT (PK)    |
| emp_id        | INT         |
| payroll_month | VARCHAR(20) |
| present_days  | INT         |
| bonus         | DECIMAL     |
| deductions    | DECIMAL     |
| final_salary  | DECIMAL     |

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/employee-management-system-streamlit.git

cd employee-management-system-streamlit
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

Create a `.env` file:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=employees_db
```

### Run Application

```bash
streamlit run main.py
```

---

## 📂 Project Structure

```text
employee-management-system-streamlit/
│
├── main.py
├── database.py
├── requirements.txt
├── .env
│
├── employees_attendence_system/
│   └── attendence.py
│
├── employees_leave_managment/
│   └── leave.py
│
├── employees_salary_managment_system/
│   └── salary.py
│
└── README.md
```

---

## 🎯 Future Improvements

* Password Hashing using bcrypt
* Email Notifications
* Attendance Reports
* Payroll PDF Generation
* Department Management Module
* Employee Profile Photos
* Cloud Deployment
* REST API Integration
* AI-Based Employee Analytics

---

## 📈 Learning Outcomes

This project demonstrates:

* Python Programming
* Streamlit Development
* SQL Database Management
* CRUD Operations
* Role-Based Authentication
* Dashboard Development
* Data Visualization
* Software Architecture Fundamentals

---

## 👨‍💻 Author

### Divyanshu Singh Nathawat

BCA (AI & Data Science)

Aspiring AI / ML Engineer

GitHub: https://github.com/Divyanshu0Raj

---

## ⭐ Support

If you found this project useful:

⭐ Star this repository

🍴 Fork this repository

📢 Share with others

---

<div align="center">

### Built with ❤️ using Python, Streamlit & MySQL

</div>
