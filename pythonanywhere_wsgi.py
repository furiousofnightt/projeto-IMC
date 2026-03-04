# This file contains the WSGI configuration required for PythonAnywhere.
# It should be used as a reference for the 'WSGI configuration file' 
# in the PythonAnywhere Web tab.

import sys
import os

# Add your project directory to the sys.path
path = os.path.dirname(os.path.abspath(__file__))
if path not in sys.path:
    sys.path.append(path)

# Set environment variables if necessary
# os.environ['FLASK_ENV'] = 'production'
# os.environ['FLASK_SECRET_KEY'] = 'your-secret-key'

from app import app as application

# Optional: if you want to use a specific port or host when running this file directly
if __name__ == "__main__":
    application.run()
