#!/bin/bash

echo "Starting ShopHub Ecommerce Website..."
echo

# Activate virtual environment
source venv/bin/activate

# Start the development server
python manage.py runserver
