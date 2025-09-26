# We are developing a to-do list using different HTTP methods (POST, GET, PUT, DELETE).

from flask import Flask, request, jsonify

app = Flask(__name__)

todos = []
next_id = 1

# Getting the full todo list
@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

# Getting a specific single todo
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    for todo in todos:             # Iterate over todos
        if todo['id'] == todo_id: # Check if id matches
            return jsonify(todo)
    return jsonify({'error': 'Todo not found'}), 404

# Creating the todo list
@app.route('/todos', methods=['POST'])
def create_todo():
    global next_id
    data = request.get_json()
    if not data or 'task' not in data:
        return josnify({'error': 'Task is required'}), 400
    
    todo = {
        'id': next_id,
        'task': data['task'],
        'completed': False
    }

    todos.append(todo)
    next_id += 1
    return jsonify(todo), 201

# Updating the existing todo list
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.get_json()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['task'] = data.get('task', todo['task'])
            todo['completed'] = data.get('completed', todo['completed'])  # fix variable name here too
            return jsonify(todo)
    return jsonify({'error': 'Todo not found'}), 404

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            todos.remove(todo)
            return jsonify({'message': 'Todo deleted'})  
    return jsonify({'error': 'Todo not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)