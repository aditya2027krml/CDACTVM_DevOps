from flask import Flask

app = Flask(__name__)

employees = [{
    "id" : 1,
    "name": "Aditya",
    "city": "Hyderabad",
    "department": "Machine Learning"
}]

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

if __name__ == "__main__":
    app.run(debug=True)