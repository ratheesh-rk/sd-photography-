# ✅ AWS Production Ready Checklist

## 🎯 Your Project Status: READY FOR AWS! 

Your WhiteNoise configuration is **production-ready** for AWS EC2. No JavaScript changes needed!

---

## ✅ What's Already Configured

### 1. WhiteNoise ✅
```python
# Middleware properly configured
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # ← Ready!
    ...
]

# Storage configured for production
if DEBUG:
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'
else:
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

### 2. Static Files ✅
```python
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'core_app/static')]
```

### 3. Environment Variables ✅
```python
DEBUG = os.environ.get('DEBUG', 'True').lower() == 'true'
SECRET_KEY = os.environ.get('SECRET_KEY', '...')
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '...').split(',')
```

### 4. JavaScript Files ✅
- ✅ No hardcoded localhost URLs
- ✅ No hardcoded /static/ paths
- ✅ All use relative paths
- ✅ No changes needed!

---

## 🚀 AWS Deployment Steps

### Step 1: Prepare EC2 Instance

```bash
# SSH into EC2
ssh -i your-key.pem ubuntu@your-ec2-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install python3-pip python3-venv nginx git -y
```

### Step 2: Clone and Setup

```bash
# Clone repository
cd /home/ubuntu
git clone https://github.com/yourusername/Sd_photography.git
cd Sd_photography

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements (includes WhiteNoise!)
pip install -r requirements.txt
```

### Step 3: Configure Environment

```bash
# Create .env file
nano .env
```

Add these variables:
```env
DEBUG=False
SECRET_KEY=your-super-secret-production-key-here
ALLOWED_HOSTS=your-domain.com,your-ec2-ip,www.your-domain.com
EMAIL_HOST_PASSWORD=your-email-password
```

### Step 4: Collect Static Files

```bash
# This is THE KEY STEP for WhiteNoise!
python manage.py collectstatic --noinput

# Verify staticfiles folder created
ls -la staticfiles/
# Should show: admin/, css/, js/, images/, videos/
```

### Step 5: Database Setup

```bash
python manage.py migrate
python manage.py createsuperuser
```

### Step 6: Test with Gunicorn

```bash
# Install if not already
pip install gunicorn

# Test run
gunicorn --bind 0.0.0.0:8000 sd_project.wsgi:application

# Visit: http://your-ec2-ip:8000
# Check if static files load!
```

### Step 7: Create Systemd Service

```bash
sudo nano /etc/systemd/system/sd_photography.service
```

Add:
```ini
[Unit]
Description=SD Photography Django Application
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/Sd_photography
Environment="PATH=/home/ubuntu/Sd_photography/venv/bin"
EnvironmentFile=/home/ubuntu/Sd_photography/.env
ExecStart=/home/ubuntu/Sd_photography/venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/home/ubuntu/Sd_photography/sd_photography.sock \
          sd_project.wsgi:application

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl start sd_photography
sudo systemctl enable sd_photography
sudo systemctl status sd_photography
```

### Step 8: Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/sd_photography
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location = /favicon.ico { 
        access_log off; 
        log_not_found off; 
    }
    
    # WhiteNoise serves static files through Django
    # But Nginx can serve them directly for better performance
    location /static/ {
        alias /home/ubuntu/Sd_photography/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias /home/ubuntu/Sd_photography/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/ubuntu/Sd_photography/sd_photography.sock;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/sd_photography /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 9: Configure Firewall

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
```

### Step 10: SSL Certificate

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

---

## 🔍 WhiteNoise on AWS - How It Works

### Option A: WhiteNoise Only (Simpler)

```
Browser → Nginx → Gunicorn → Django → WhiteNoise → staticfiles/
```

**Nginx config:**
```nginx
location / {
    proxy_pass http://unix:/path/to/app.sock;
}
# No /static/ location needed!
```

### Option B: Nginx + WhiteNoise (Faster - Recommended)

```
Browser → Nginx → staticfiles/ (direct)
Browser → Nginx → Gunicorn → Django (for dynamic content)
```

**Nginx config:**
```nginx
location /static/ {
    alias /path/to/staticfiles/;
}

location / {
    proxy_pass http://unix:/path/to/app.sock;
}
```

**Both work perfectly! Option B is slightly faster.**

---

## 📝 JavaScript - No Changes Needed!

### Why No Changes?

Your JavaScript files use:
- ✅ Relative paths
- ✅ Django template tags in HTML
- ✅ No hardcoded URLs

### Example (Already Correct):

**HTML Template:**
```html
<script src="{% static 'js/main.js' %}"></script>
```

**Renders as:**
```html
<!-- Development -->
<script src="/static/js/main.js"></script>

<!-- Production (with manifest) -->
<script src="/static/js/main.a1b2c3d4.js"></script>
```

**JavaScript files don't need to know about this!**

---

## 🎨 Static Files on AWS - Complete Flow

### Development (Your Local Machine):
```
1. Edit: core_app/static/css/style.css
2. Django serves directly from core_app/static/
3. Browser loads: http://localhost:8000/static/css/style.css
```

### Production (AWS EC2):
```
1. Push to GitHub: git push origin main
2. Pull on EC2: git pull origin main
3. Collect static: python manage.py collectstatic --noinput
4. WhiteNoise serves from: staticfiles/
5. Browser loads: https://yourdomain.com/static/css/style.css
```

---

## 🔧 Post-Deployment Commands

### Every Time You Update Code:

```bash
# On EC2
cd /home/ubuntu/Sd_photography
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput  # ← IMPORTANT!
sudo systemctl restart sd_photography
sudo systemctl restart nginx
```

### Or Use Deploy Script:

```bash
chmod +x deploy.sh
./deploy.sh
```

---

## ✅ Pre-Deployment Checklist

### Code Ready:
- [x] WhiteNoise in MIDDLEWARE
- [x] STATICFILES_STORAGE configured
- [x] Environment variables setup
- [x] .env.example created
- [x] .gitignore excludes staticfiles/
- [x] requirements.txt includes whitenoise
- [x] JavaScript uses relative paths

### AWS Ready:
- [ ] EC2 instance created
- [ ] Security group allows HTTP (80), HTTPS (443), SSH (22)
- [ ] Domain DNS pointed to EC2 IP
- [ ] SSH key downloaded

### Deployment Ready:
- [ ] Code pushed to GitHub
- [ ] .env file prepared (don't commit!)
- [ ] Database backup (if migrating)
- [ ] Email credentials ready

---

## 🐛 Common Issues & Solutions

### Issue 1: Static files 404 on AWS

**Cause:** Forgot to run collectstatic

**Solution:**
```bash
python manage.py collectstatic --noinput
sudo systemctl restart sd_photography
```

### Issue 2: CSS/JS not loading

**Cause:** Wrong file permissions

**Solution:**
```bash
sudo chmod -R 755 staticfiles/
sudo chown -R ubuntu:www-data staticfiles/
```

### Issue 3: Old CSS loading

**Cause:** Browser cache or old staticfiles

**Solution:**
```bash
# Clear and re-collect
python manage.py collectstatic --clear --noinput

# Hard refresh browser (Ctrl+F5)
```

### Issue 4: Background images not showing

**Cause:** Images not collected or wrong path

**Solution:**
```bash
# Check images exist
ls staticfiles/images/banner/baground/
# Should show: 3.jpg, 4.JPG

# Re-collect if missing
python manage.py collectstatic --noinput
```

---

## 🎯 Testing Static Files on AWS

### 1. Test Static URLs Directly

```bash
# After deployment, test these URLs:
https://yourdomain.com/static/css/style.css
https://yourdomain.com/static/js/main.js
https://yourdomain.com/static/images/banner/baground/3.jpg
https://yourdomain.com/static/images/logos/logo.jpg
```

### 2. Check Response Headers

```bash
curl -I https://yourdomain.com/static/css/style.css

# Should see:
# Content-Encoding: gzip
# Cache-Control: max-age=31536000, public, immutable
```

### 3. Test Page Load

```bash
# Visit your site
https://yourdomain.com/

# Open DevTools → Network tab
# All static files should load with 200 status
# Check if gzip compression is active
```

---

## 📊 Performance Optimization

### 1. WhiteNoise Compression ✅
Already enabled! WhiteNoise automatically compresses:
- CSS files
- JavaScript files
- SVG files
- HTML files (if served as static)

### 2. Browser Caching ✅
WhiteNoise sets optimal cache headers:
```
Cache-Control: max-age=31536000, public, immutable
```

### 3. Image Optimization
Your project already has image compression:
```bash
python compress_images.py
```

### 4. CDN (Optional)
For even better performance, add CloudFront:
- Create CloudFront distribution
- Point to your EC2 domain
- Update STATIC_URL in production

---

## 🔒 Security Checklist

- [x] DEBUG=False in production
- [x] Strong SECRET_KEY
- [x] ALLOWED_HOSTS configured
- [ ] SSL certificate installed
- [ ] Firewall configured
- [ ] Database password strong
- [ ] .env file not in git

---

## 📈 Monitoring

### Check Application Status:
```bash
sudo systemctl status sd_photography
```

### View Logs:
```bash
# Application logs
sudo journalctl -u sd_photography -f

# Nginx logs
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

### Check Static Files:
```bash
# List collected files
ls -lah staticfiles/

# Check file sizes
du -sh staticfiles/
```

---

## 🎉 Summary

### Your Project is AWS-Ready! ✅

**WhiteNoise Configuration:**
- ✅ Middleware configured
- ✅ Storage backend set
- ✅ Compression enabled
- ✅ Caching optimized

**JavaScript:**
- ✅ No changes needed
- ✅ Uses relative paths
- ✅ Works with Django templates

**Deployment:**
- ✅ Just run `collectstatic`
- ✅ WhiteNoise handles the rest
- ✅ No additional configuration needed

### Next Steps:

1. Push code to GitHub
2. Set up EC2 instance
3. Clone repository
4. Create .env file
5. Run `collectstatic`
6. Start application
7. Configure Nginx
8. Install SSL

**You're ready to deploy!** 🚀

---

## 📞 Need Help?

If you encounter issues during deployment:

1. Check this checklist
2. Review AWS_EC2_DEPLOYMENT_GUIDE.md
3. Check application logs
4. Verify environment variables
5. Test static URLs directly

**Remember:** Always run `collectstatic` after pulling new code!
