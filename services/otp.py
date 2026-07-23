import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from core.settings import settings
import secrets
import string
from db.redis import add_otp
import asyncio
def generate_otp():
    # otp = ""
    # for _ in len(6):
    #     otp.join(secrets.choice(string.digits))
    return "".join(secrets.choice(string.digits) for _ in range(6))

async def send_otp_to_user(recipient_email: str):
    sender_email = "iqmbenzy@gmail.com"
    otp = generate_otp()
    app_password = settings.GMAIL_APP_PASSWORD

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = "Your OTP Verification Code"
    

    body = f"""
    <html>
        <body>
            <h2>Welcome to MEE</h2>
            <p>Your verification code is: <strong>{otp}</strong></p>
            <p>This code will expire in 5 minutes.</p>
        </body>
    </html>
    """
  
    message.attach(MIMEText(body, "html"))

    
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        print(f'sending')
        await add_otp(recipient_email,otp)
        server.sendmail(sender_email, recipient_email, message.as_string())
        print(f'success')
    except Exception as e:
        print(f"Failed to send email: {e}")
        
    finally:
        server.quit()