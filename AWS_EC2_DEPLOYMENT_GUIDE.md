# AWS EC2 Deployment Guide for SD Photography

## Overview
This guide covers deploying your Django project to AWS EC2 with static files handling.

---

## Option 1: WhiteNoise (Recommended - Simpler Setup)

### Why WhiteNoise?
- No additional AWS services needed
- Simpler configuration
- Works great for small to medium traffic
- Static files served directly from EC2

### Steps:

#### 1. Update .gitignore
The `staticfiles/` folder is currently ignored. This is CORRECT - you should NOT commit collected static files to git.

#### 2. On Your EC2 Instance, After Deployment:

```bash
# SSH into your EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Navigate to your project
cd /path/to/Sd_photography

# Activate virtual environment
source venv/bin/activate

# Set environment variables
export DEBUG=False
export SECRET_KEY='your-production-secret-key'
export ALLOWED_HOSTS='your-domain.com,your-ec2-ip'

# Collect static files
python manage.py collectstatic --noinput

# This will create the staticfiles folder on EC2
```

#### 3. Your Current Settings are Already Configured!
Your `settings.py` already has WhiteNoise configured correctly:
- WhiteNoise middleware is added
- `STATICFILES_STORAGE` uses WhiteNoise in production
- `STATIC_ROOT` points to `staticfiles/`

#### 4. Nginx Configuration (if using Nginx)

Create `/etc/nginx/sites-available/sd_photography`:

```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        alias /path/to/Sd_photography/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias /path/to/Sd_photography/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/path/to/Sd_photography/sd_photography.sock;
    }
}
```

---

## Option 2: AWS S3 for Static Files (Better for High Traffic)

### Why S3?
- Better for high traffic websites
- CDN integration with CloudFront
- Offloads static file serving from EC2
- Better scalability

### Steps:

#### 1. Create S3 Bucket

```bash
# Using AWS CLI
aws s3 mb s3://sd-photography-static --region us-east-1
```

Or create via AWS Console:
- Go to S3 → Create Bucket
- Name: `sd-photography-static`
- Region: Choose closest to your users
- Uncheck "Block all public access"
- Create bucket

#### 2. Set Bucket Policy

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::sd-photography-static/*"
        }
    ]
}
```

#### 3. Install Required Packages

Add to `requirements.txt`:
```
boto3==1.28.85
django-storages==1.14.2
```

#### 4. Update settings.py

Your settings already have S3 configuration! Just need to set environment variables:

```python
# These are already in your settings.py
# Just set these environment variables on EC2:

export AWS_ACCESS_KEY_ID='your-access-key'
export AWS_SECRET_ACCESS_KEY='your-secret-key'
export AWS_STORAGE_BUCKET_NAME='sd-photography-static'
export AWS_S3_REGION_NAME='us-east-1'
export DEBUG=False
```

#### 5. Create IAM User for S3 Access

1. Go to IAM → Users → Create User
2. Name: `sd-photography-s3-user`
3. Attach policy: `AmazonS3FullAccess` (or create custom policy)
4. Save Access Key ID and Secret Access Key

#### 6. Collect Static Files to S3

```bash
# On your EC2 instance
python manage.py collectstatic --noinput

# This will upload all static files to S3
```

---

## Complete EC2 Deployment Steps

### 1. Prepare Your EC2 Instance

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install python3-pip python3-venv nginx git -y

# Install PostgreSQL (recommended for production)
sudo apt install postgresql postgresql-contrib -y
```

### 2. Clone Your Repository

```bash
cd /home/ubuntu
git clone https://github.com/yourusername/Sd_photography.git
cd Sd_photography
```

### 3. Set Up Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Create Environment Variables File

```bash
nano .env
```

Add:
```env
DEBUG=False
SECRET_KEY=your-super-secret-key-here
ALLOWED_HOSTS=your-domain.com,your-ec2-ip,localhost
DATABASE_URL=postgresql://user:password@localhost/dbname

# For S3 (if using Option 2)
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_STORAGE_BUCKET_NAME=sd-photography-static
AWS_S3_REGION_NAME=us-east-1

# Email settings
EMAIL_HOST_PASSWORD=your-email-password
```

### 5. Update settings.py to Load .env

Add at the top of `settings.py`:

```python
from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()
```

Install python-dotenv:
```bash
pip install python-dotenv
```

### 6. Run Migrations and Collect Static

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

### 7. Set Up Gunicorn

```bash
pip install gunicorn

# Test gunicorn
gunicorn --bind 0.0.0.0:8000 sd_project.wsgi
```

Create systemd service `/etc/systemd/system/sd_photography.service`:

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

### 8. Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/sd_photography
```

Add configuration (see Option 1 above for full config)

```bash
sudo ln -s /etc/nginx/sites-available/sd_photography /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 9. Configure Firewall

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
```

### 10. Set Up SSL with Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

---

## Deployment Checklist

- [ ] EC2 instance created and running
- [ ] Security group allows HTTP (80), HTTPS (443), SSH (22)
- [ ] Domain pointed to EC2 IP address
- [ ] Code cloned from GitHub
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Environment variables configured
- [ ] Database migrations run
- [ ] Static files collected (to EC2 or S3)
- [ ] Gunicorn service running
- [ ] Nginx configured and running
- [ ] SSL certificate installed
- [ ] Firewall configured

---

## Troubleshooting

### Static Files Not Loading

**If using WhiteNoise:**
```bash
# Check if staticfiles folder exists
ls -la staticfiles/

# Re-collect static files
python manage.py collectstatic --clear --noinput

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log
```

**If using S3:**
```bash
# Check S3 bucket
aws s3 ls s3://sd-photography-static/

# Test S3 access
python manage.py collectstatic --noinput --verbosity 2

# Check environment variables
echo $AWS_ACCESS_KEY_ID
echo $AWS_STORAGE_BUCKET_NAME
```

### Common Issues

1. **403 Forbidden on static files**
   - Check file permissions: `sudo chmod -R 755 staticfiles/`
   - Check Nginx user: `sudo chown -R www-data:www-data staticfiles/`

2. **Static files not found**
   - Verify STATIC_ROOT path in settings.py
   - Run collectstatic again
   - Check Nginx static location path

3. **S3 upload fails**
   - Verify IAM credentials
   - Check bucket policy
   - Verify bucket region matches settings

---

## Recommended: WhiteNoise for Your Project

For your project, I recommend **Option 1 (WhiteNoise)** because:
- Simpler setup
- No additional AWS costs
- Your traffic level doesn't require S3
- Already configured in your settings
- Easier to maintain

Your static files will be served efficiently from EC2 with WhiteNoise's compression and caching.

---

## Quick Deploy Script

Create `deploy.sh`:

```bash
#!/bin/bash

# Pull latest code
git pull origin main

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Restart services
sudo systemctl restart sd_photography
sudo systemctl restart nginx

echo "Deployment complete!"
```

Make executable:
```bash
chmod +x deploy.sh
```

---

## Support

If you encounter issues:
1. Check logs: `sudo journalctl -u sd_photography -f`
2. Check Nginx logs: `sudo tail -f /var/log/nginx/error.log`
3. Verify environment variables are loaded
4. Test static files URL directly in browser

---

**Remember:** Never commit `.env` file or sensitive credentials to GitHub!
