#!/bin/bash
# Build script for Render deployment

# Set Python version
export PYTHON_VERSION=3.11.0

# Install system dependencies
apt-get update
apt-get install -y build-essential libpq-dev python3-dev

# Install Python dependencies with specific versions to avoid compilation issues
pip install --upgrade pip
pip install --no-cache-dir pydantic==2.4.2
pip install --no-cache-dir -r requirements.txt

# Install Node.js dependencies for frontend
cd frontend
npm install
npm run build