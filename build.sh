#!/usr/bin/env bash
# Build script for Render (Linux). Runs once per deploy.
set -o errexit

# 1. Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 2. Install Node dependencies & compile the Tailwind production bundle
npm ci
npm run build

# 3. Collect compressed + hashed static files (served by WhiteNoise)
python manage.py collectstatic --noinput

# 4. Apply database migrations
python manage.py migrate --noinput
