# 4. Extend CRUD with Update and Delete:  
#     a. Add API endpoints to update student name by ID.  
#     b. Add endpoint to delete a student record. 

from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("students.db")

# PUT - Update student name
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json

    with connect_db() as con:
        cur = con.execute(
            "UPDATE students SET name=? WHERE id=?",
            (data['name'], id)
        )

    if cur.rowcount == 0:
        return jsonify({"message": "Student not found"}), 404

    return jsonify({"message": "Student updated"})

# DELETE - Delete student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    with connect_db() as con:
        cur = con.execute(
            "DELETE FROM students WHERE id=?", (id,)
        )

    if cur.rowcount == 0:
        return jsonify({"message": "Student not found"}), 404

    return jsonify({"message": "Student deleted"})

if __name__ == '__main__':
    app.run(port=5001, debug=True)





# from flask import Flask, request, jsonify
# import sqlite3

# app = Flask(__name__)

# def connect_db():
#     return sqlite3.connect("students.db")

# # PUT - Update student name
# @app.route('/students/<int:id>', methods=['PUT'])
# def update_student(id):
#     with connect_db() as con:
#         cur = con.execute("UPDATE students SET name=? WHERE id=?", (request.json['name'], id))

#     if cur.rowcount == 0:
#         return jsonify({"message": "Student not found"}), 404

#     return jsonify({"message": "Student updated"})

# # DELETE - Delete student
# @app.route('/students/<int:id>', methods=['DELETE'])
# def delete_student(id):
#     with connect_db() as con:
#         cur = con.execute("DELETE FROM students WHERE id=?", (id,))

#     if cur.rowcount == 0:
#         return jsonify({"message": "Student not found"}), 404

#     return jsonify({"message": "Student deleted"})

# if __name__ == '__main__':
#     app.run(port=5001, debug=True)