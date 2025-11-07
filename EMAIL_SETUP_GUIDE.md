# Email Setup Guide for SD Photography Contact Form

## Overview
The contact form has been configured to send emails to `sdphotographya@gmail.com` when someone submits the form. The system will also send an auto-reply to the person who submitted the form.

## What's Been Set Up

### 1. Email Configuration
- **SMTP Server**: Gmail (smtp.gmail.com)
- **Port**: 587 (TLS)
- **From Email**: sdphotographya@gmail.com
- **To Email**: sdphotographya@gmail.com

### 2. Email Templates
- **Contact Form Notification**: Sent to SD Photography with all form details
- **Auto-Reply**: Sent to the person who submitted the form

### 3. Features
- Professional HTML email templates
- Form validation with error handling
- reCAPTCHA protection
- Auto-reply confirmation emails

## Setup Instructions

### Step 1: Gmail App Password Setup
1. Go to your Google Account settings
2. Enable 2-Factor Authentication if not already enabled
3. Go to Security → App passwords
4. Generate a new app password for "Mail"
5. Copy the generated password

### Step 2: Environment Variables
Create a `.env` file in your project root with:
```
EMAIL_HOST_PASSWORD=your-gmail-app-password-here
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Test the Setup
1. Run your Django server
2. Go to the contact form on your website
3. Fill out and submit the form
4. Check that emails are sent to both addresses

## How It Works

### When Someone Submits the Contact Form:
1. **Form Validation**: Checks all required fields and reCAPTCHA
2. **Email to SD Photography**: Sends detailed form submission to sdphotographya@gmail.com
3. **Auto-Reply**: Sends confirmation email to the person who submitted the form
4. **Success Message**: Shows success message on the website

### Email Content Sent to SD Photography:
- Full name, email, phone
- Wedding date and venue
- Service required
- Message content
- Direct reply button

### Auto-Reply Email Content:
- Thank you message
- Next steps information
- Contact information
- Social media links

## Troubleshooting

### Common Issues:
1. **"Authentication failed"**: Check your Gmail app password
2. **"Connection refused"**: Ensure EMAIL_HOST_PASSWORD is set
3. **Emails not sending**: Check Django logs for error messages

### Development vs Production:
- **Development**: Uses console backend (emails printed to console)
- **Production**: Uses SMTP backend (actual emails sent)

## Security Features
- reCAPTCHA protection against spam
- Input sanitization
- Rate limiting (can be enabled)
- CSRF protection

## Customization
You can modify the email templates in:
- `core_app/templates/core_app/emails/contact_form.html`
- `core_app/templates/core_app/emails/auto_reply.html`

## Support
If you encounter issues, check:
1. Django logs for error messages
2. Gmail app password is correct
3. Environment variables are set
4. Network connectivity to Gmail servers
