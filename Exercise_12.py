# 12. Improve API using AI:  
# a. Take an existing API and improve response format using AI.  
# b. Add proper status messages and structure. 

from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Priya"}
]

@app.route('/students', methods=['GET'])
def get_students():

    if not students:
        return jsonify({
            "status": "error",
            "message": "No students found",
            "data": []
        }), 404

    return jsonify({
        "status": "success",
        "message": "Students retrieved successfully",
        "data": students
    }), 200


if __name__ == '__main__':
    app.run(debug=True)