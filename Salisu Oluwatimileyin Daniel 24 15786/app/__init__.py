from flask import Flask

def create_app():
    # Initialize the Flask application
    app = Flask(__name__)

    # Import routes inside the function to prevent circular imports
    from .routes import main_bp
    app.register_blueprint(main_bp)

    return app