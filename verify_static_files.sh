#!/bin/bash
# Static Files Verification Script for SD Photography
# This script tests if static files are properly configured and accessible

echo "🔍 Testing static files configuration..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

print_status() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Test 1: Check if staticfiles directory exists
echo ""
echo "1. Checking staticfiles directory..."
if [ -d "staticfiles" ]; then
    print_status "staticfiles directory exists"
    echo "   Contents: $(ls staticfiles/ | wc -l) items"
else
    print_error "staticfiles directory NOT found"
    echo "   Run: python manage.py collectstatic --noinput"
fi

# Test 2: Check static files configuration
echo ""
echo "2. Testing Django static files configuration..."
python manage.py collectstatic --dry-run --noinput > /dev/null 2>&1
if [ $? -eq 0 ]; then
    print_status "Django static files configuration is valid"
else
    print_error "Django static files configuration has issues"
fi

# Test 3: Find specific static files
echo ""
echo "3. Locating key static files..."
files_to_check=(
    "css/style.css"
    "images/banner/baground/3.jpg"
    "js/main.js"
    "videos/reels/reel 1.1.mp4"
)

for file in "${files_to_check[@]}"; do
    echo -n "   Finding $file... "
    result=$(python manage.py findstatic "$file" 2>/dev/null | grep -v "Found" | head -1)
    if [ -n "$result" ]; then
        print_status "Found"
    else
        print_error "Not found"
    fi
done

# Test 4: Check static files in templates
echo ""
echo "4. Checking static file references in templates..."
if grep -r "{% static " core_app/templates/ > /dev/null 2>&1; then
    static_count=$(grep -r "{% static " core_app/templates/ | wc -l)
    print_status "Found $static_count static file references in templates"
else
    print_warning "No static file references found in templates"
fi

# Test 5: Check WhiteNoise middleware
echo ""
echo "5. Verifying WhiteNoise configuration..."
if grep -q "whitenoise.middleware.WhiteNoiseMiddleware" sd_project/settings.py; then
    middleware_count=$(grep -c "whitenoise.middleware.WhiteNoiseMiddleware" sd_project/settings.py)
    if [ "$middleware_count" -eq 1 ]; then
        print_status "WhiteNoise middleware properly configured (1 instance)"
    else
        print_error "WhiteNoise middleware appears $middleware_count times (should be 1)"
    fi
else
    print_error "WhiteNoise middleware not found in settings"
fi

# Test 6: Check static files storage
echo ""
echo "6. Checking static files storage configuration..."
if grep -q "whitenoise.storage" sd_project/settings.py; then
    print_status "WhiteNoise storage backend configured"
else
    print_error "WhiteNoise storage backend not configured"
fi

# Test 7: Test actual file serving (if server is running)
echo ""
echo "7. Testing static file serving (if Django server is running)..."
declare -a urls=(
  "http://localhost:8000/static/css/style.css"
  "http://localhost:8000/static/js/main.js"
  "http://localhost:8000/static/js/navbar.js"
  "http://localhost:8000/static/images/logos/logo11.png"
  "http://localhost:8000/static/videos/reels/reel_2.mp4"
  "http://localhost:8000/static/videos/video_1.mp4"
)

for u in "${urls[@]}"; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "$u")
  if [ "$code" = "200" ]; then
    print_status "200 OK: $u"
  elif [ "$code" = "404" ]; then
    print_error "404 Not Found: $u"
  elif [ "$code" = "403" ]; then
    print_error "403 Forbidden: $u (check permissions)"
  elif [ "$code" = "500" ]; then
    print_error "500 Server Error: $u"
  else
    print_warning "Status $code: $u"
  fi
done

# Test 8: Check for common issues
echo ""
echo "8. Checking for common static files issues..."

# Check for duplicate middleware
if grep -c "whitenoise.middleware.WhiteNoiseMiddleware" sd_project/settings.py | grep -q "[2-9]"; then
    print_error "Duplicate WhiteNoise middleware detected"
fi

# Check for conflicting storage backends
if grep -q "storages.backends.s3boto3" sd_project/settings.py && grep -q "whitenoise.storage" sd_project/settings.py; then
    print_warning "Both S3 and WhiteNoise storage backends configured (may cause conflicts)"
fi

# Check file permissions
if [ -d "staticfiles" ]; then
    if [ ! -r "staticfiles" ]; then
        print_error "staticfiles directory is not readable"
    fi
fi

echo ""
echo "📋 Summary:"
echo "- Use: python manage.py collectstatic --clear --noinput"
echo "- Confirm files exist in staticfiles/ for CSS/JS/images/videos"
echo "- If videos fail, ensure proper filenames and MIME types (mp4)"
echo ""
echo "To fix any issues found:"
echo "1. Run: python manage.py collectstatic --clear --noinput"
echo "2. Check your settings.py configuration"
echo "3. Ensure proper file permissions"
echo "4. Restart your Django server"
echo ""
echo "For EC2 deployment, use: ./deploy_ec2_fixed.sh"
echo ""
print_status "Static files verification complete!"