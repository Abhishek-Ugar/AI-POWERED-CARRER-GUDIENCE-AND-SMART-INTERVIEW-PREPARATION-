# Password Reset Email Setup Guide

## Current Status
✅ Email backend is now configured to send real emails
✅ Database migrations applied (sites framework enabled)
✅ Email templates created
✅ Site domain configured for localhost:8000

---

## Step 1: Configure Gmail Credentials

### Get Gmail App Password
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable "2-Step Verification" if not already enabled
3. Go to "App passwords" section
4. Select "Mail" and "Windows Computer" (or your device)
5. Google will generate a 16-character app password
6. Copy this password

### Update settings.py
Edit `career_ai/career_ai/settings.py` and replace:

```python
EMAIL_HOST_USER = 'your-email@gmail.com'  # Replace with your Gmail address
EMAIL_HOST_PASSWORD = 'your-app-password'  # Replace with the 16-char app password
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'  # Replace with your Gmail address
```

**Example:**
```python
EMAIL_HOST_USER = 'careeraidemo@gmail.com'
EMAIL_HOST_PASSWORD = 'abcd efgh ijkl mnop'  # Don't include spaces in actual code
DEFAULT_FROM_EMAIL = 'careeraidemo@gmail.com'
```

---

## Step 2: Test the Password Reset Flow

### Start the development server
```bash
python manage.py runserver
```

### Test Steps
1. Open browser: `http://localhost:8000/login/`
2. Click "Forgot Password?" link
3. Enter a registered user's email address
4. Submit the form
5. Check the registered email inbox for the password reset link
6. Click the link in the email
7. Set a new password
8. Confirm success

---

## Step 3: For Production Deployment

Update settings.py with your production domain:

```python
SITE_DOMAIN = 'yourdomain.com'  # Your actual domain
```

Then run:
```bash
python manage.py setup_site --domain yourdomain.com --name "Career AI"
```

Also add your domain to ALLOWED_HOSTS:
```python
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
```

---

## Alternative Email Backends

### Using SendGrid
```python
EMAIL_BACKEND = 'sendgrid_backend.SendgridBackend'
SENDGRID_API_KEY = 'your-sendgrid-api-key'
DEFAULT_FROM_EMAIL = 'your-email@example.com'
```

### Using AWS SES
```python
EMAIL_BACKEND = 'django_ses.SESBackend'
AWS_SES_ACCESS_KEY_ID = 'your-access-key'
AWS_SES_SECRET_ACCESS_KEY = 'your-secret-key'
AWS_SES_REGION = 'us-east-1'
AWS_SES_REGION_ENDPOINT = 'email.us-east-1.amazonaws.com'
```

---

## Troubleshooting

### "SMTPAuthenticationError: Authentication failed"
- Check your Gmail app password is correct (16 characters)
- Ensure 2-Step Verification is enabled on Gmail
- Check EMAIL_HOST_USER matches the Gmail account

### Email not received
- Check spam/junk folder
- Verify email address is correctly registered in the database
- Check Django logs for any errors

### Link expiration
- Password reset links expire after 24 hours (configurable in settings.py)
- Users can request a new link if needed

---

## Configuration Variables

To change password reset link expiration, add to settings.py:

```python
PASSWORD_RESET_TIMEOUT = 86400  # 24 hours in seconds (default)
```

---

## Email Templates

Custom email templates are located at:
- Text: `portal/templates/emails/password_reset_email.txt`
- HTML: `portal/templates/emails/password_reset_email.html`

You can edit these to customize the email message.
