from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
import logging

logger = logging.getLogger(__name__)

def send_contact_form_email(form_data):
    """
    Send contact form email to SD Photography
    """
    try:
        # Prepare email content
        subject = f'New Contact Form Submission from {form_data["name"]}'
        
        # Create HTML email content
        html_message = render_to_string('core_app/emails/contact_form.html', {
            'form_data': form_data
        })
        
        # Create plain text version
        plain_message = strip_tags(html_message)
        
        # Send email
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=['sdphotographya@gmail.com'],
            html_message=html_message,
            fail_silently=False,
        )
        
        logger.info(f"Contact form email sent successfully from {form_data['email']}")
        return True, "Email sent successfully"
        
    except Exception as e:
        logger.error(f"Failed to send contact form email: {str(e)}")
        return False, f"Failed to send email: {str(e)}"

def send_auto_reply_email(user_email, user_name):
    """
    Send auto-reply email to the user who submitted the form
    """
    try:
        subject = 'Thank you for contacting SD Photography'
        
        # Create HTML email content
        html_message = render_to_string('core_app/emails/auto_reply.html', {
            'user_name': user_name
        })
        
        # Create plain text version
        plain_message = strip_tags(html_message)
        
        # Send email
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user_email],
            html_message=html_message,
            fail_silently=False,
        )
        
        logger.info(f"Auto-reply email sent successfully to {user_email}")
        return True, "Auto-reply sent successfully"
        
    except Exception as e:
        logger.error(f"Failed to send auto-reply email: {str(e)}")
        return False, f"Failed to send auto-reply: {str(e)}"
