from flask import Blueprint, jsonify, request
from app.patterns.facade import TaskFacade

api_bp = Blueprint('api', __name__)
task_facade = TaskFacade()


@api_bp.route('/tasks', methods=['GET'])
def get_tasks():
    sort_by = request.args.get('sort_by', 'priority')
    tasks = task_facade.get_all_tasks(sort_by=sort_by)
    return jsonify([task.to_dict() for task in tasks])


@api_bp.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    
    task = task_facade.create_task(
        title=data['title'],
        description=data.get('description'),
        priority=data.get('priority', 'medium'),
        category=data.get('category', 'general'),
        start_date=data.get('start_date'),
        end_date=data.get('end_date')
    )
    return jsonify(task.to_dict()), 201


@api_bp.route('/tasks/<int:task_id>/toggle', methods=['PUT'])
def toggle_task(task_id):
    task = task_facade.toggle_task_completion(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task.to_dict())


@api_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    success = task_facade.delete_task(task_id)
    if not success:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify({'message': 'Task deleted successfully'})
