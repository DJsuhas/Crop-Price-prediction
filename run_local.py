#!/usr/bin/env python3
"""
Local development server script for Windows
Uses waitress instead of gunicorn for Windows compatibility
"""

from waitress import serve
from app import app

if __name__ == '__main__':
    print("Starting local development server with waitress...")
    print("Server will be available at: http://localhost:8080")
    print("Press Ctrl+C to stop the server")
    
    # Serve the Flask app using waitress
    serve(app, host='0.0.0.0', port=8080)
