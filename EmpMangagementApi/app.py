from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return {
        "message" : "Welcome to Employee Management API",
        "application" : "Employee Management API",
        "version" : "1.0.0"
    }

if __name__ == "__main__":
    app.run(debug=True)