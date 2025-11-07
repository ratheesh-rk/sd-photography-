#!/bin/bash
# Fixed EC2 Deployment Script for SD Photography
# This script handles static files correctly for AWS EC2 deployment

echo "🚀 Starting EC2 deployment with fixed static files configuration..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if we're in the right directory
if [ ! -f "manage.py" ]; then
    print_error "manage.py not found. Please run this script from your project root directory."
    exit 1
fi

print_status "Current directory: $(pwd)"

# Set environment variables (adjust these for your setup)
export DEBUG=False
export SECRET_KEY='your-production-secret-key-here'
export ALLOWED_HOSTS='your-domain.com,your-ec2-public-ip'

print_status "Environment variables set:"
echo "DEBUG=$DEBUG"
echo "ALLOWED_HOSTS=$ALLOWED_HOSTS"

# Activate virtual environment
print_status "Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    print_status "Virtual environment activated"
else
    print_warning "Virtual environment not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
fi

# Install/update dependencies
print_status "Installing dependencies..."
pip install -r requirements.txt

# Run migrations
print_status "Running database migrations..."
python manage.py migrate --noinput

# CRITICAL: Collect static files
print_status "Collecting static files..."
python manage.py collectstatic --noinput --clear

# Verify static files were collected
print_status "Verifying static files collection..."
if [ -d "staticfiles" ]; then
    print_status "✅ staticfiles directory created successfully"
    echo "Contents:"
    ls -la staticfiles/
    
    # Check specific directories
    if [ -d "staticfiles/css" ]; then
        print_status "✅ CSS files collected"
    fi
    
    if [ -d "staticfiles/images" ]; then
        print_status "✅ Image files collected"
    fi
    
    if [ -d "staticfiles/js" ]; then
        print_status "✅ JavaScript files collected"
    fi
    
    if [ -d "staticfiles/videos" ]; then
        print_status "✅ Video files collected"
    fi
else
    print_error "❌ staticfiles directory not created!"
    exit 1
fi

# Fix permissions
print_status "Setting correct permissions for static files..."
chmod -R 755 staticfiles/
chown -R $USER:www-data staticfiles/ 2>/dev/null || print_warning "Could not change ownership (may need sudo)"

# Test static files
print_status "Testing static file serving..."
python manage.py findstatic css/style.css
python manage.py findstatic images/banner/baground/3.jpg

# Create systemd service file (optional)
print_status "Creating systemd service file..."
cat > sd_photography.service << EOF
[Unit]
Description=SD Photography Django Application
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/Sd_photography
Environment=PATH=/home/ubuntu/Sd_photography/venv/bin
ExecStart=/home/ubuntu/Sd_photography/venv/bin/gunicorn --access-logfile - --workers 3 --bind unix:/home/ubuntu/Sd_photography/sd_photography.sock sd_project.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
EOF

print_status "Systemd service file created. To install:"
echo "sudo cp sd_photography.service /etc/systemd/system/"
echo "sudo systemctl daemon-reload"
echo "sudo systemctl start sd_photography"
echo "sudo systemctl enable sd_photography"

# Final instructions
print_status "🎉 Deployment preparation complete!"
echo ""
echo "Next steps:"
echo "1. Configure your web server (Nginx)"
echo "2. Start your application with: gunicorn sd_project.wsgi:application"
echo "3. Test static files at: http://your-domain.com/static/css/style.css"
echo "4. Test images at: http://your-domain.com/static/images/banner/baground/3.jpg"
echo ""
echo "To verify static files are working:"
echo "curl -I http://localhost:8000/static/css/style.css"
echo ""
print_status "✅ Fixed static files configuration applied successfully!"
print_status "Your static files should now load correctly on AWS EC2."