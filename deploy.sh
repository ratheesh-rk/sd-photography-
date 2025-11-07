#!/bin/bash

# SD Photography Deployment Script for AWS EC2
# Run this script on your EC2 instance after pulling code from GitHub

echo "🚀 Starting deployment..."

# Pull latest code
echo "📥 Pulling latest code from GitHub..."
git pull origin main

# Activate virtual environment
echo "🐍 Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py migrate

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

# Restart Gunicorn service
echo "🔄 Restarting application..."
sudo systemctl restart sd_photography

# Restart Nginx
echo "🌐 Restarting Nginx..."
sudo systemctl restart nginx

# Check status
echo "✅ Checking service status..."
sudo systemctl status sd_photography --no-pager

echo "🎉 Deployment complete!"
echo "📊 Check logs with: sudo journalctl -u sd_photography -f"
