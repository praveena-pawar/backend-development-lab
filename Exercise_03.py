# 3. Implement CRUD API with Database:  
#     a. Create a “students” table in SQLite/MySQL.  
#     b. Implement API to insert and fetch student records. 

from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Create database and table
def connect_db():
    return sqlite3.connect("students.db")

with connect_db() as con:
    con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            age INTEGER
        )
    """)

# POST - Add student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json

    with connect_db() as con:
        cur = con.execute(
            "INSERT INTO students (name, email, age) VALUES (?, ?, ?)",
            (data['name'], data['email'], data['age'])
        )

    return jsonify({"message": "Student added", "id": cur.lastrowid})

# GET - Display all students
@app.route('/students', methods=['GET'])
def get_students():
    with connect_db() as con:
        rows = con.execute("SELECT * FROM students").fetchall()

    return jsonify(rows)

if __name__ == '__main__':
    app.run(port=5000, debug=True)













# from flask import Flask, request, jsonify
# import sqlite3

# app = Flask(__name__)

# con = sqlite3.connect("students.db")
# con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT, age INTEGER)")
# con.close()

# @app.route('/students', methods=['POST'])
# def add_student():
#     data = request.json

#     con = sqlite3.connect("students.db")
#     cur = con.execute("INSERT INTO students (name, email, age) VALUES (?, ?, ?)", (data['name'], data['email'], data['age']))
#     con.commit()
#     con.close()

#     return jsonify({"message": "Student added", "id": cur.lastrowid})

# @app.route('/students', methods=['GET'])
# def get_students():
#     con = sqlite3.connect("students.db")
#     rows = con.execute("SELECT * FROM students").fetchall()
#     con.close()

#     return jsonify(rows)

# if __name__ == '__main__':
#     app.run(debug=True)