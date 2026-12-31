# Employee Management System

A portfolio-ready employee directory and CRUD application built with Python, Streamlit and SQLite.

## Features
- Add employee records with name, email, department, role, salary and joining date.
- View and search employee records.
- Edit existing records.
- Delete records with a confirmation step.
- Dashboard metrics: employee count, department count and average salary.
- Export the filtered employee directory to CSV.
- SQLite database is created automatically on first launch.

## Tech stack
- Python
- Streamlit
- SQLite
- Pandas

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:
   ```bash
   streamlit run app.py
   ```

6. Open the local URL printed in the terminal (usually http://localhost:8501).

## Database
The app creates `employees.db` in the project directory. This file is intentionally excluded from Git using `.gitignore`; each user gets a local database.

## Suggested screenshots
After running the app, add screenshots of:
- Employee directory with sample records
- Add employee form
- Dashboard metrics

Save them in a `screenshots/` folder and embed them here if desired.

## Important
This is a learning/portfolio demo. It does not include authentication, role-based permissions, encryption, audit logs or production deployment hardening. Use fictional sample data only; do not enter real employee personal or salary information.

## Resume wording (only after you build, run and understand it)
"Built a Python-based Employee Management System using Streamlit and SQLite, implementing employee record creation, search, update, deletion and CSV export."
