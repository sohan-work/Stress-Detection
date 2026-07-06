#!/bin/bash
# Startup script for Stress Detection application

VENV_PYTHON=".venv/bin/python"

echo "=========================================="
echo "Stress Detection in IT Employee - Startup"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -f "$VENV_PYTHON" ]; then
    echo "❌ Virtual environment not found at $VENV_PYTHON"
    echo "Creating virtual environment..."
    python3 -m venv .venv
    echo "✓ Virtual environment created"
    echo ""
    echo "Installing dependencies..."
    .venv/bin/python -m pip install --upgrade pip
    .venv/bin/python -m pip install -r requirements.txt
    echo "✓ Dependencies installed"
    echo ""
fi

# Run migrations
echo "Running database migrations..."
$VENV_PYTHON manage.py migrate --noinput
echo ""

# Run system checks
echo "Running Django system checks..."
$VENV_PYTHON manage.py check
echo ""

# Start the development server
echo "=========================================="
echo "Starting Django development server..."
echo "Access the application at: http://127.0.0.1:8000"
echo "Press CTRL+C to stop the server"
echo "=========================================="
echo ""

$VENV_PYTHON manage.py runserver 8000
