# reCAPTCHA Setup Guide for SD Photography

## 1. Get reCAPTCHA Keys

1. Go to [Google reCAPTCHA Admin Console](https://www.google.com/recaptcha/admin)
2. Sign in with your Google account
3. Click the "+" button to create a new site
4. Choose "reCAPTCHA v3" (recommended for better user experience)
5. Add your domain(s):
   - For development: `localhost`, `127.0.0.1`
   - For production: your actual domain
6. Accept the terms and click "Submit"
7. Copy your **Site Key** (public) and **Secret Key** (private)

## 2. Configure Environment Variables

Add these to your environment variables or `.env` file:

```bash
RECAPTCHA_PUBLIC_KEY=your-actual-public-key-here
RECAPTCHA_PRIVATE_KEY=your-actual-secret-key-here
```

## 3. For Production Deployment

If you're deploying to Railway or another platform:

1. Go to your project's environment variables section
2. Add:
   - `RECAPTCHA_PUBLIC_KEY` = your public key
   - `RECAPTCHA_PRIVATE_KEY` = your secret key

## 4. Test the Implementation

1. Install the required package: `pip install django-recaptcha==3.0.0`
2. Run migrations: `python manage.py migrate`
3. Start your server: `python manage.py runserver`
4. Go to the contact page and test the form

## 5. reCAPTCHA v3 Features

- **Invisible**: Users don't need to check boxes or solve puzzles
- **Score-based**: Returns a score from 0.0 to 1.0
- **Lower threshold**: Set to 0.85 by default (can be adjusted in settings.py)
- **Better UX**: Minimal friction for legitimate users

## 6. Customization Options

You can adjust the reCAPTCHA settings in `sd_project/settings.py`:

```python
RECAPTCHA_REQUIRED_SCORE = 0.85  # Adjust threshold (0.0 to 1.0)
```

## 7. Troubleshooting

- **Form not submitting**: Check that both keys are set correctly
- **reCAPTCHA not visible**: Ensure the captcha app is in INSTALLED_APPS
- **Validation errors**: Check the reCAPTCHA score threshold

## 8. Security Notes

- Never commit your secret key to version control
- Use environment variables for sensitive data
- The public key is safe to expose in frontend code
- reCAPTCHA v3 provides protection against bots while maintaining good UX

