import sqlite3
from pathlib import Path
import pandas as pd
import streamlit as st

DB_PATH = Path(__file__).with_name("employees.db")

st.set_page_config(page_title="Employee Management System", page_icon="👥", layout="wide")

def connect():
    return sqlite3.connect(DB_PATH)

def initialize_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                department TEXT NOT NULL,
                role TEXT NOT NULL,
                salary REAL NOT NULL CHECK(salary >= 0),
                joining_date TEXT NOT NULL
            )
        """)

def load_employees():
    with connect() as conn:
        return pd.read_sql_query("SELECT * FROM employees ORDER BY id DESC", conn)

def add_employee(name, email, department, role, salary, joining_date):
    with connect() as conn:
        conn.execute(
            """INSERT INTO employees
               (name, email, department, role, salary, joining_date)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (name.strip(), email.strip().lower(), department, role, float(salary), str(joining_date))
        )

def update_employee(emp_id, name, email, department, role, salary, joining_date):
    with connect() as conn:
        conn.execute(
            """UPDATE employees
               SET name=?, email=?, department=?, role=?, salary=?, joining_date=?
               WHERE id=?""",
            (name.strip(), email.strip().lower(), department, role, float(salary), str(joining_date), int(emp_id))
        )

def delete_employee(emp_id):
    with connect() as conn:
        conn.execute("DELETE FROM employees WHERE id=?", (int(emp_id),))

initialize_db()
st.title("Employee Management System")
st.caption("A beginner-friendly CRUD application built with Python, Streamlit and SQLite.")

employees = load_employees()
c1, c2, c3 = st.columns(3)
c1.metric("Total employees", len(employees))
c2.metric("Departments", employees["department"].nunique() if not employees.empty else 0)
c3.metric("Average salary", f"{employees['salary'].mean():,.0f}" if not employees.empty else "—")

tab_view, tab_add, tab_edit, tab_delete = st.tabs(["Employee directory", "Add employee", "Edit employee", "Delete employee"])

with tab_view:
    st.subheader("Employee directory")
    if employees.empty:
        st.info("No employee records yet. Add an employee using the next tab.")
    else:
        search = st.text_input("Search by name, email, department or role")
        shown = employees
        if search:
            mask = employees.astype(str).apply(
                lambda col: col.str.contains(search, case=False, na=False)
            ).any(axis=1)
            shown = employees[mask]
        st.dataframe(shown, use_container_width=True, hide_index=True)
        st.download_button(
            "Download employee list as CSV",
            shown.to_csv(index=False).encode("utf-8"),
            file_name="employees.csv",
            mime="text/csv"
        )

with tab_add:
    st.subheader("Add a new employee")
    with st.form("add_employee_form", clear_on_submit=True):
        name = st.text_input("Full name")
        email = st.text_input("Email")
        department = st.selectbox("Department", ["Engineering", "Data", "Marketing", "Sales", "HR", "Operations", "Finance", "Other"])
        role = st.text_input("Job title")
        salary = st.number_input("Annual salary", min_value=0.0, step=1000.0)
        joining_date = st.date_input("Joining date")
        submitted = st.form_submit_button("Add employee", type="primary")
        if submitted:
            if not name.strip() or not email.strip() or not role.strip():
                st.error("Please complete name, email and job title.")
            elif "@" not in email or "." not in email.split("@")[-1]:
                st.error("Enter a valid email address.")
            else:
                try:
                    add_employee(name, email, department, role, salary, joining_date)
                    st.success("Employee added successfully.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("That email address already exists.")

with tab_edit:
    st.subheader("Edit an employee")
    if employees.empty:
        st.info("Add an employee before editing.")
    else:
        selected = st.selectbox(
            "Select employee",
            employees["id"].tolist(),
            format_func=lambda x: f"{x} — {employees.loc[employees.id == x, 'name'].iloc[0]}"
        )
        row = employees.loc[employees.id == selected].iloc[0]
        with st.form("edit_employee_form"):
            name = st.text_input("Full name", value=row["name"])
            email = st.text_input("Email", value=row["email"])
            departments = ["Engineering", "Data", "Marketing", "Sales", "HR", "Operations", "Finance", "Other"]
            dept_index = departments.index(row["department"]) if row["department"] in departments else 7
            department = st.selectbox("Department", departments, index=dept_index)
            role = st.text_input("Job title", value=row["role"])
            salary = st.number_input("Annual salary", min_value=0.0, value=float(row["salary"]), step=1000.0)
            joining_date = st.date_input("Joining date", value=pd.to_datetime(row["joining_date"]).date())
            submitted = st.form_submit_button("Save changes", type="primary")
            if submitted:
                if not name.strip() or not email.strip() or not role.strip():
                    st.error("Name, email and job title are required.")
                else:
                    try:
                        update_employee(selected, name, email, department, role, salary, joining_date)
                        st.success("Employee updated.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("That email address is already used by another employee.")

with tab_delete:
    st.subheader("Delete an employee")
    if employees.empty:
        st.info("No employee records to delete.")
    else:
        selected = st.selectbox(
            "Choose employee to delete",
            employees["id"].tolist(),
            format_func=lambda x: f"{x} — {employees.loc[employees.id == x, 'name'].iloc[0]}",
            key="delete_employee_id"
        )
        st.warning("Deleting a record cannot be undone.")
        confirm = st.checkbox("I understand and want to delete this employee.")
        if st.button("Delete employee", disabled=not confirm):
            delete_employee(selected)
            st.success("Employee deleted.")
            st.rerun()

st.divider()
st.caption("Portfolio project demo. Do not store sensitive employee information in this sample application.")
