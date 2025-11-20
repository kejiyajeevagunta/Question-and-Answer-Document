"""
app.py
-------
This is the main entry point of the Flask application.
It initializes the Flask app and registers all route blueprints.
"""

from flask import Flask
from routes.main_routes import main_blueprint  # Import the routes module

# Create the Flask app
app = Flask(__name__)

# Register our routes (keeps code modular)
app.register_blueprint(main_blueprint)

# Run the Flask development server
if __name__ == "__main__":
    app.run(debug=True)
