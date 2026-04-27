"""
Main Application Entry Point
Initializes and runs the Flask application
"""

from app import create_app


def main():
    """Initialize and run the Flask application"""
    app = create_app()
    
    # Health check endpoint
    @app.route('/health', methods=['GET'])
    def health():
        return {'status': 'healthy'}, 200
    
    # Root endpoint
    @app.route('/', methods=['GET'])
    def index():
        return {
            'app': 'Task Manager API',
            'version': '1.0.0',
            'endpoints': [
                'GET /api/tasks - Get all tasks',
                'POST /api/tasks - Create new task',
                'GET /api/tasks/<id> - Get specific task',
                'PUT /api/tasks/<id> - Update task',
                'PATCH /api/tasks/<id>/complete - Complete task',
                'DELETE /api/tasks/<id> - Delete task',
                'GET /api/tasks/stats/count - Get task count'
            ]
        }, 200
    
    print("=" * 50)
    print("Task Manager API Server Starting...")
    print("=" * 50)
    print("Available at http://localhost:5000")
    print("API Documentation: http://localhost:5000")
    print("=" * 50)
    
    return app


if __name__ == '__main__':
    app = main()
    app.run(debug=True, host='0.0.0.0', port=5000)
