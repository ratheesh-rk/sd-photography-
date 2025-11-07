# SD Photography - Deployment Instructions

## 📋 Prerequisites

- AWS EC2 instance (Ubuntu 20.04 or later)
- Domain name pointed to EC2 IP
- GitHub repository access
- Basic knowledge of Linux commands

## 🚀 Quick Start

### 1. Clone Repository on EC2

```bash
cd /home/ubuntu
git clone https://github.com/yourusername/Sd_photography.git
cd Sd_photography
```

### 2. Set Up Environment

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy example env file
cp .env.example .env

# Edit with your values
nano .env
```

Required variables:
```env
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=your-domain.com,your-ec2-ip
EMAIL_HOST_PASSWORD=your-email-password
```

### 4. Collect Static Files

```bash
# This creates the staticfiles folder
python manage.py collectstatic --noinput
```

### 5. Run Migrations

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Test Application

```bash
# Test with Django dev server
python manage.py runserver 0.0.0.0:8000

# Or test with Gunicorn
gunicorn --bind 0.0.0.0:8000 sd_project.wsgi
```

## 📁 Static Files Handling

### Important Notes:

1. **staticfiles/ folder is NOT in git** (and shouldn't be)
2. **Static files are collected on the server** after deployment
3. **WhiteNoise serves static files** in production

### How It Works:

```
Development (DEBUG=True):
- Django serves static files from core_app/static/

Production (DEBUG=False):
- Run: python manage.py collectstatic
- Creates: staticfiles/ folder
- WhiteNoise serves files from staticfiles/
```

### After Each Deployment:

```bash
# Always run this after pulling new code
python manage.py collectstatic --noinput
```

## 🔧 Production Setup

### Option 1: WhiteNoise (Recommended)

Already configured! Just:
1. Set `DEBUG=False`
2. Run `collectstatic`
3. WhiteNoise handles the rest

### Option 2: AWS S3

If you need S3 for static files:

1. Create S3 bucket
2. Set environment variables:
```env
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_STORAGE_BUCKET_NAME=your-bucket
AWS_S3_REGION_NAME=us-east-1
```
3. Run `collectstatic` (uploads to S3)

## 🔄 Deployment Workflow

### First Time Setup:
1. Clone repo
2. Create venv
3. Install requirements
4. Configure .env
5. Run migrations
6. Collect static files
7. Set up Gunicorn + Nginx
8. Configure SSL

### Regular Updates:
```bash
# Use the deploy script
chmod +x deploy.sh
./deploy.sh
```

Or manually:
```bash
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart sd_photography
```

## 📝 Important Files

- `.env` - Environment variables (NOT in git)
- `.env.example` - Template for .env
- `requirements.txt` - Python dependencies
- `deploy.sh` - Deployment script
- `AWS_EC2_DEPLOYMENT_GUIDE.md` - Full deployment guide

## 🐛 Troubleshooting

### Static Files Not Loading

```bash
# Check if staticfiles exists
ls -la staticfiles/

# Re-collect
python manage.py collectstatic --clear --noinput

# Check permissions
sudo chmod -R 755 staticfiles/
sudo chown -R www-data:www-data staticfiles/
```

### Application Not Starting

```bash
# Check logs
sudo journalctl -u sd_photography -f

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Verify environment variables
cat .env
```

### Database Issues

```bash
# Check migrations
python manage.py showmigrations

# Run migrations
python manage.py migrate

# Check database connection
python manage.py dbshell
```

## 📚 Documentation

- Full deployment guide: `AWS_EC2_DEPLOYMENT_GUIDE.md`
- Django docs: https://docs.djangoproject.com/
- WhiteNoise docs: http://whitenoise.evans.io/

## 🔒 Security Checklist

- [ ] DEBUG=False in production
- [ ] Strong SECRET_KEY set
- [ ] .env file not in git
- [ ] ALLOWED_HOSTS configured
- [ ] SSL certificate installed
- [ ] Firewall configured
- [ ] Database password strong
- [ ] AWS credentials secured

## 📞 Support

For issues:
1. Check logs first
2. Review AWS_EC2_DEPLOYMENT_GUIDE.md
3. Verify environment variables
4. Test static files URL directly

---

**Remember:** 
- Never commit `.env` or sensitive data to git
- Always run `collectstatic` after deployment
- Keep your SECRET_KEY secret!
