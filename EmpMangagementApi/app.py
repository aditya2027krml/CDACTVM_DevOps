from flask import Flask

app = Flask(__name__)

employees = [{
    "id" : 1,
    "name": "Aditya",
    "city": "Hyderabad",
    "department": "Machine Learning"
},
{
    "id" : 2,
    "name": "Hareetima",
    "city": "Kolkata",
    "department": "Machine Learning"
},

{
    "id" : 3,
    "name": "Samvit",
    "city": "Mangalore",
    "department": "Machine Learning"
}

]

@app.get("/")
def home():
    return {
        "message" : "Welcome to Employee Management API",
        "application" : "Employee Management API",
        "version" : "1.0.0"
    }

@app.get("/employees")
def get_employees():
    return employees, 200

@app.get("/employees/<int:employee_id>")
def get_employee(employee_id):
    employee = next((emp for emp in employees if emp["id"] == employee_id), None)
    if employee:
        return employee, 200
    else:
        return {"error": "Employee not found"}, 404

if __name__ == "__main__":
    app.run(debug=True)