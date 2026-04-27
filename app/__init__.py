"""
Task Manager App - Main Application Package
This package contains the core application components
"""

from flask import Flask
from app.routes import tasks_bp

def create_app(config=None):
    """Application factory function"""
    app = Flask(__name__)
    
    if config:
        app.config.update(config)
    else:
        app.config['DEBUG'] = True
    
    # Register blueprints
    app.register_blueprint(tasks_bp)
    
    return app
