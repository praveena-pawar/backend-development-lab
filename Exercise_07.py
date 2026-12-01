# // AI-ASSISTED + REAL-WORLD PROBLEMS  
# // 7. Build a Task Manager API:  
# // a. Create API with endpoints to add and view tasks (title, status).  
# // b. Use AI to generate initial structure and refine it. 

from flask import Flask, request, jsonify

app = Flask(__name__)

tasks = []

# GET - View all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)


# POST - Add a new task
@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()

    title = data.get('title')
    status = data.get('status')

    if not title or not title.strip():
        return jsonify({"message": "Title is required"}), 400

    if not status or not status.strip():
        return jsonify({"message": "Status is required"}), 400

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "status": status
    }

    tasks.append(task)

    return jsonify({
        "message": "Task added successfully",
        "task": task
    }), 201


if __name__ == '__main__':
    app.run(debug=True)




