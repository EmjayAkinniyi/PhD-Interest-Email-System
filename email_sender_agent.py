import smtplib
import ssl
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

def send_email(email_content, recipient_email):
    """
    Send email via Gmail SMTP.
    """
    print(f"📧 Preparing to send email to {recipient_email}...")
    
    sender_email = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")
    
    if not sender_email or not app_password:
        raise ValueError("Gmail credentials not found in .env file!")
    
    msg = EmailMessage()
    msg['Subject'] = email_content['subject']
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg.set_content(email_content['body'])
    
    try:
        context = ssl.create_default_context()
        
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(sender_email, app_password)
            server.send_message(msg)
        
        print("✅ Email sent successfully!")
        return {"status": "success", "message": "Email sent!"}
        
    except Exception as e:
        print(f"❌ Failed to send email: {str(e)}")
        return {"status": "failed", "error": str(e)}