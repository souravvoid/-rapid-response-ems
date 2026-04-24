#!/bin/bash
set -e

echo "Setting up Rapid Response EMS..."

echo "1. Creating virtual environment..."
python3 -m venv .venv

echo "2. Activating virtual environment & installing dependencies..."
source .venv/bin/activate
pip install -r requirements.txt

echo "3. Seeding the database..."
python seed.py

echo "Setup complete! You can now run the app with:"
echo "source .venv/bin/activate && python run.py"
