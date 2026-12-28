import sqlite3
from flask import Flask, request

app = Flask(__name__)
DB_NAME = "employees.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            city TEXT NOT NULL,
            department TEXT NOT NULL
        )
    """)
    # Seed initial data only if table is empty
    count = conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0]
    if count == 0:
        initial_data = [
            ("Aditya", "Hyderabad", "Machine Learning"),
            ("Hareetima", "Kolkata", "Machine Learning"),
            ("Samvit", "Mangalore", "Machine Learning"),
        ]
        conn.executemany(
            "INSERT INTO employees (name, city, department) VALUES (?, ?, ?)",
            initial_data,
        )
    conn.commit()
    conn.close()


# Initialize database on startup
init_db()


@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API",
        "application": "Employee Management API",
        "version": "1.0.0",
    }


# 1. READ ALL (GET)
@app.get("/employees")
def get_employees():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM employees").fetchall()
    conn.close()
    return [dict(row) for row in rows], 200


# 2. READ ONE (GET)
@app.get("/employees/<int:employee_id>")
def get_employee(employee_id):
    conn = get_db_connection()
    row = conn.execute(
        "SELECT * FROM employees WHERE id = ?", (employee_id,)
    ).fetchone()
    conn.close()

    if row:
        return dict(row), 200
    return {"error": "Employee not found"}, 404


# 3. CREATE (POST)
@app.post("/employees")
def add_employee():
    data = request.get_json()

    if not data or not all(k in data for k in ("name", "city", "department")):
        return {
            "error": "Missing required fields: name, city, department"
        }, 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO employees (name, city, department) VALUES (?, ?, ?)",
        (data["name"], data["city"], data["department"]),
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "id": new_id,
        "name": data["name"],
        "city": data["city"],
        "department": data["department"],
    }, 201


# 4. UPDATE (PUT)
@app.put("/employees/<int:employee_id>")
def update_employee(employee_id):
    data = request.get_json()
    if not data:
        return {"error": "Request body must be JSON"}, 400

    conn = get_db_connection()
    existing = conn.execute(
        "SELECT * FROM employees WHERE id = ?", (employee_id,)
    ).fetchone()

    if not existing:
        conn.close()
        return {"error": "Employee not found"}, 404

    # Keep existing values if any field is omitted in the PUT request
    name = data.get("name", existing["name"])
    city = data.get("city", existing["city"])
    department = data.get("department", existing["department"])

    conn.execute(
        "UPDATE employees SET name = ?, city = ?, department = ? WHERE id = ?",
        (name, city, department, employee_id),
    )
    conn.commit()
    conn.close()

    return {
        "id": employee_id,
        "name": name,
        "city": city,
        "department": department,
    }, 200


# 5. DELETE (DELETE)
@app.delete("/employees/<int:employee_id>")
def delete_employee(employee_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
    conn.commit()
    deleted_count = cursor.rowcount
    conn.close()

    if deleted_count == 0:
        return {"error": "Employee not found"}, 404

    return {
        "message": f"Employee with ID {employee_id} deleted successfully"
    }, 200


if __name__ == "__main__":
    app.run(debug=True)
