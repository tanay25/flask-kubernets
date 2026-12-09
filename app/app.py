from flask import Flask, render_template, request, redirect
import mysql.connector
import os

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-service"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "employee_db")
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/employees", methods=["GET", "POST"])
def employees():
    db = get_db()
    cursor = db.cursor()

    if request.method == "POST":
        name = request.form["name"]
        salary = request.form["salary"]

        cursor.execute(
            "INSERT INTO employees(name, salary) VALUES(%s, %s)",
            (name, salary)
        )
        db.commit()

    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("index.html", employees=data)

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)