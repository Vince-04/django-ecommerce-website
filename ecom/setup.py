#!/usr/bin/env python
"""
Setup script for ShopHub Ecommerce Website
This script helps initialize the project and set up the database.
"""

import os
import sys
import subprocess

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running command '{command}': {e}")
        return None

def main():
    print("=== ShopHub Ecommerce Website Setup ===")
    print()
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print("Creating virtual environment...")
        run_command('python -m venv venv')
        print("Virtual environment created successfully!")
    else:
        print("Virtual environment already exists.")
    
    # Activate virtual environment and install dependencies
    print("\nInstalling dependencies...")
    if os.name == 'nt':  # Windows
        activate_cmd = 'venv\\Scripts\\activate && pip install -r requirements.txt'
    else:  # Unix/Linux/Mac
        activate_cmd = 'source venv/bin/activate && pip install -r requirements.txt'
    
    run_command(activate_cmd)
    print("Dependencies installed successfully!")
    
    # Run migrations
    print("\nRunning database migrations...")
    if os.name == 'nt':  # Windows
        migrate_cmd = 'venv\\Scripts\\activate && python manage.py makemigrations && python manage.py migrate'
    else:  # Unix/Linux/Mac
        migrate_cmd = 'source venv/bin/activate && python manage.py makemigrations && python manage.py migrate'
    
    run_command(migrate_cmd)
    print("Database migrations completed!")
    
    # Populate with sample data
    print("\nPopulating database with sample data...")
    if os.name == 'nt':  # Windows
        populate_cmd = 'venv\\Scripts\\activate && python manage.py populate_data'
    else:  # Unix/Linux/Mac
        populate_cmd = 'source venv/bin/activate && python manage.py populate_data'
    
    run_command(populate_cmd)
    print("Sample data added successfully!")
    
    print("\n=== Setup Complete! ===")
    print("\nTo start the development server:")
    if os.name == 'nt':  # Windows
        print("1. Activate virtual environment: venv\\Scripts\\activate")
        print("2. Run server: python manage.py runserver")
    else:  # Unix/Linux/Mac
        print("1. Activate virtual environment: source venv/bin/activate")
        print("2. Run server: python manage.py runserver")
    
    print("\nThe application will be available at: http://127.0.0.1:8000/")
    print("Admin panel: http://127.0.0.1:8000/admin/")
    print("\nDefault admin credentials:")
    print("Username: admin")
    print("Password: (you'll need to set this when you first access the admin panel)")

if __name__ == '__main__':
    main()
