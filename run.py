#!/usr/bin/env python
"""
Campus Security System - Startup Script
Run this script to start both the backend API and serve the frontend
"""

import os
import sys
import subprocess

# Resolve all paths relative to this file's directory for reliability
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    print("=" * 60)
    print("Campus Security System")
    print("=" * 60)
    print()
    
    # Check if database exists (relative to this script directory)
    db_path = os.path.join(BASE_DIR, 'instance', 'campus_security.db')
    if not os.path.exists(db_path):
        seed_script = os.path.join(BASE_DIR, 'seed_data.py')
        if os.path.exists(seed_script):
            print("Database not found. Creating and seeding database...")
            subprocess.run([sys.executable, seed_script], cwd=BASE_DIR)
            print()
        else:
            print("Database not found and seed_data.py is missing. Skipping seeding.")
            print(f"Expected at: {seed_script}")
            print()
    
    print("Starting server...")
    print()
    print("Frontend URLs:")
    print("  Dashboard:           http://localhost:5000/")
    print("  Entity Resolution:   http://localhost:5000/Entity-resolution.html")
    print("  Timeline Analysis:   http://localhost:5000/Timeline.html")
    print("  Alerts:              http://localhost:5000/Alerts.html")
    print("  Predictive:          http://localhost:5000/Predictive.html")
    print("  Settings:            http://localhost:5000/Settings.html")
    print()
    print("API Base URL:          http://localhost:5000/api")
    print("API Health Check:      http://localhost:5000/api/health")
    print()
    print("=" * 60)
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    # Start the Flask app and skip Flask's automatic .env loading (handled in app.py)
    env = os.environ.copy()
    env['FLASK_SKIP_DOTENV'] = '1'
    app_script = os.path.join(BASE_DIR, 'app.py')
    subprocess.run([sys.executable, app_script], env=env, cwd=BASE_DIR)

if __name__ == '__main__':
    main()
