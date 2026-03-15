import smtplib
import random
import string
from datetime import datetime, timedelta
from typing import Optional, Dict
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings

class OTPService:
    def __init__(self):
        self.otp_store: Dict[str, Dict] = {}
    
    def generate_otp(self, email: str, length: int = 6) -> str:
        """Generate a numeric OTP"""
        otp = ''.join(random.choices(string.digits, k=length))
        
        self.otp_store[email] = {
            'otp': otp,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(minutes=10),
            'attempts': 0
        }
        
        return otp
    
    def send_otp_email(self, email: str, otp: str) -> bool:
        """Send OTP via email"""
        if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
            print(f"OTP for {email}: {otp}")
            return True
        
        try:
            msg = MIMEMultipart()
            msg['From'] = settings.SMTP_FROM_EMAIL or settings.SMTP_USER
            msg['To'] = email
            msg['Subject'] = 'FitTrackPro - Your OTP Code'
            
            body = f"""
            <html>
            <body style="font-family: Arial, sans-serif; padding: 20px;">
                <div style="max-width: 500px; margin: 0 auto; background: #f5f5f5; padding: 30px; border-radius: 10px;">
                    <h2 style="color: #2563eb; text-align: center;">FitTrackPro</h2>
                    <p style="font-size: 16px; color: #333;">Your verification code is:</p>
                    <div style="background: #2563eb; color: white; font-size: 32px; font-weight: bold; 
                                text-align: center; padding: 15px; border-radius: 8px; letter-spacing: 8px;">
                        {otp}
                    </div>
                    <p style="font-size: 14px; color: #666; margin-top: 20px;">
                        This code will expire in 10 minutes.<br>
                        If you didn't request this, please ignore this email.
                    </p>
                </div>
            </body>
            </html>
            """
            
            msg.attach(MIMEText(body, 'html'))
            
            server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT)
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.sendmail(settings.SMTP_USER, email, msg.as_string())
            server.quit()
            
            return True
        except Exception as e:
            print(f"Email sending failed: {e}")
            print(f"OTP for {email}: {otp}")
            return True
    
    def verify_otp(self, email: str, otp: str) -> bool:
        """Verify the OTP"""
        if email not in self.otp_store:
            return False
        
        stored = self.otp_store[email]
        
        if datetime.now() > stored['expires_at']:
            del self.otp_store[email]
            return False
        
        if stored['attempts'] >= 3:
            del self.otp_store[email]
            return False
        
        if stored['otp'] == otp:
            del self.otp_store[email]
            return True
        
        stored['attempts'] += 1
        return False
    
    def resend_otp(self, email: str) -> Optional[str]:
        """Resend OTP to email"""
        if email in self.otp_store:
            stored = self.otp_store[email]
            if datetime.now() < stored['expires_at'] and stored['attempts'] < 3:
                return None
        
        return self.generate_otp(email)

otp_service = OTPService()
