import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from src.config.setting import settings

logger = logging.getLogger(__name__)

async def send_verification_email(to_email: str, token: str) -> bool:
    """Send email verification with improved HTML template and error handling"""
    
    if not to_email or not token:
        logger.error("Email or token is missing")
        return False
    
    subject = "Verifikasi Email Anda - RecruitmentJobs"
    verification_link = f"{settings.FRONTEND_URL}/verify-email/{token}"

    html_body = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
    </head>
    <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                 margin: 0; padding: 0; background-color: #f5f7fa;">
        
        <div style="max-width: 600px; margin: 0 auto; background-color: white;">
            <!-- Header with blue accent -->
            <div style="height: 4px; background: linear-gradient(90deg, #1e88e5 0%, #42a5f5 100%);"></div>
            
            <!-- Main content -->
            <div style="padding: 40px 30px; text-align: center;">
                
                <!-- Welcome title -->
                <h1 style="color: #1e88e5; font-size: 28px; font-weight: 700; 
                           margin: 0 0 10px 0; letter-spacing: -0.5px;">
                    Selamat Datang!
                </h1>
                
                <!-- Subtitle -->
                <p style="color: #666; font-size: 16px; margin: 0 0 40px 0; line-height: 1.5;">
                    Selamat atas pendaftaran Anda di<br>
                    <strong>Website RecruitmentJobs</strong> 🎉
                </p>
                
                <!-- Illustration placeholder -->
                <div style="margin: 30px 0 40px 0;">
                    <div style="width: 150px; height: 120px; margin: 0 auto; 
                               background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
                               border-radius: 15px; display: flex; align-items: center; 
                               justify-content: center; border: 3px solid #2196f3;">
                        <div style="font-size: 48px;">💼</div>
                    </div>
                </div>
                
                <!-- Description -->
                <p style="color: #555; font-size: 15px; line-height: 1.6; 
                          margin: 0 0 30px 0; max-width: 400px; margin-left: auto; margin-right: auto;">
                    Silakan klik tombol di bawah ini untuk<br>
                    konfirmasi akun pendaftaran Anda
                </p>
                
                <!-- CTA Button -->
                <div style="margin: 40px 0;">
                    <a href="{verification_link}" 
                       style="display: inline-block; 
                              padding: 15px 40px; 
                              background: linear-gradient(135deg, #1e88e5 0%, #1976d2 100%);
                              color: white; 
                              text-decoration: none; 
                              border-radius: 8px; 
                              font-weight: 600;
                              font-size: 16px;
                              box-shadow: 0 4px 12px rgba(30, 136, 229, 0.3);
                              transition: all 0.3s ease;">
                       Verifikasi Email
                    </a>
                </div>
                
                <!-- Security notice -->
                <div style="margin-top: 30px; padding: 15px; 
                           border-left: 4px solid #ff9800; background-color: #fff8e1;">
                    <p style="margin: 0; font-size: 12px; color: #e65100; text-align: left;">
                        <strong>⚠️ Perhatian Keamanan:</strong><br>
                        • Link ini akan kedaluwarsa dalam 2 jam<br>
                        • Jika Anda tidak membuat akun ini, abaikan email ini<br>
                        • Jangan bagikan link ini kepada orang lain
                    </p>
                </div>
                
            </div>
            
            <!-- Footer -->
            <div style="padding: 20px 30px; background-color: #f8f9fa; 
                        border-top: 1px solid #e0e0e0; text-align: center;">
                <p style="margin: 0 0 10px 0; font-size: 12px; color: #666;">
                    © 2024 RecruitmentJobs. Semua hak cipta dilindungi.
                </p>
                <p style="margin: 0; font-size: 11px; color: #999;">
                    Ini adalah pesan otomatis, mohon jangan membalas email ini.
                </p>
            </div>
            
        </div>
    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"RecruitmentJobs <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())
        
        logger.info(f"Verification email sent successfully to {to_email}")
        return True
        
    except smtplib.SMTPAuthenticationError:
        logger.error(f"SMTP authentication failed for {to_email}")
        return False
    except smtplib.SMTPRecipientsRefused:
        logger.error(f"Recipient refused: {to_email}")
        return False
    except smtplib.SMTPServerDisconnected:
        logger.error("SMTP server disconnected unexpectedly")
        return False
    except Exception as e:
        logger.error(f"Unexpected error sending email to {to_email}: {e}")
        return False


async def send_interview_schedule_email(to_email: str,fullname: str,  interview_link: str, interview_date: str, interview_time: str) -> bool:
    """Send interview schedule email with error handling"""
    
    if not to_email or not interview_link or not interview_date or not interview_time:
        logger.error("Email or interview details are missing")
        return False
    
    subject = "Jadwal Wawancara Anda - RecruitmentJobs"

    html_body = f"""
    <html>
    <body>
        <h2>Halo {fullname},</h2>
        <p>Selamat! Anda telah dijadwalkan untuk wawancara melalui Zoom.</p>
        <p><strong>Detail Wawancara:</strong></p>
        <ul>
            <li><strong>Tanggal:</strong> {interview_date}</li>
            <li><strong>Waktu:</strong> {interview_time}</li>
            <li><strong>Link Zoom:</strong> <a href="{interview_link}">{interview_link}</a></li>
        </ul>
        <p>Silakan klik link di atas untuk bergabung pada waktu yang telah ditentukan.</p>
        <p>Semoga sukses!</p>
        <p>Salam,<br>Tim RecruitmentJobs</p>
    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"RecruitmentJobs <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())
        
        logger.info(f"Interview schedule email sent successfully to {to_email}")
        return True
    except smtplib.SMTPAuthenticationError:
        logger.error(f"SMTP authentication failed for {to_email}")
        return False
    except smtplib.SMTPRecipientsRefused:
        logger.error(f"Recipient refused: {to_email}")
        return False
    except smtplib.SMTPServerDisconnected:
        logger.error("SMTP server disconnected unexpectedly")
        return False
    except Exception as e:
        logger.error(f"Unexpected error sending email to {to_email}: {e}")
        return False
    
async def send_interview_reschedule_email(
    to_email: str,
    fullname: str,
    interview_link: str,
    interview_date: str,
    interview_time: str
) -> bool:
    """Send email when interview is rescheduled"""

    if not to_email or not interview_link or not interview_date or not interview_time:
        logger.error("Missing interview reschedule details")
        return False

    subject = "Perubahan Jadwal Wawancara Anda - RecruitmentJobs"

    html_body = f"""
    <html>
    <body>
        <h2>Halo {fullname},</h2>
        <p>Jadwal wawancara Anda telah <strong>diubah (reschedule)</strong>.</p>

        <p><strong>Jadwal Wawancara Terbaru:</strong></p>
        <ul>
            <li><strong>Tanggal Baru:</strong> {interview_date}</li>
            <li><strong>Waktu Baru:</strong> {interview_time}</li>
            <li><strong>Link Zoom:</strong> <a href="{interview_link}">{interview_link}</a></li>
        </ul>

        <p>Silakan pastikan Anda mengikuti jadwal terbaru ini.</p>
        
        <p>Jika ada pertanyaan, Anda dapat menghubungi tim kami.</p>

        <p>Salam,<br>Tim RecruitmentJobs</p>
    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"RecruitmentJobs <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())

        logger.info(f"Reschedule interview email sent successfully to {to_email}")
        return True

    except smtplib.SMTPAuthenticationError:
        logger.error(f"SMTP authentication failed for {to_email}")
        return False
    except smtplib.SMTPRecipientsRefused:
        logger.error(f"Recipient refused: {to_email}")
        return False
    except smtplib.SMTPServerDisconnected:
        logger.error("SMTP server disconnected unexpectedly")
        return False
    except Exception as e:
        logger.error(f"Unexpected error sending reschedule email to {to_email}: {e}")
        return False
    

async def send_application_rejection_email(to_email: str, fullname: str, reason_rejection: str) -> bool:
    """Send application rejection email with error handling"""
    
    if not to_email or not reason_rejection:
        logger.error("Email or rejection reason is missing")
        return False
    
    subject = "Status Aplikasi Anda - RecruitmentJobs"

    html_body = f"""
    <html>
    <body>
        <h2>Halo {fullname},</h2>
        <p>Terima kasih telah meluangkan waktu untuk melamar di RecruitmentJobs.</p>
        <p>Setelah mempertimbangkan dengan seksama, kami menyesal untuk memberitahukan bahwa aplikasi Anda tidak berhasil kali ini.</p>
        <p><strong>Alasan Penolakan:</strong> {reason_rejection}</p>
        <p>Kami menghargai minat Anda pada perusahaan kami dan mendorong Anda untuk melamar kembali di masa depan.</p>
        <p>Salam hangat,<br>Tim RecruitmentJobs</p>
    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"RecruitmentJobs <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())
        
        logger.info(f"Rejection email sent successfully to {to_email}")
        return True
    except smtplib.SMTPAuthenticationError:
        logger.error(f"SMTP authentication failed for {to_email}")
        return False
    except smtplib.SMTPRecipientsRefused:
        logger.error(f"Recipient refused: {to_email}")
        return False
    except smtplib.SMTPServerDisconnected:
        logger.error("SMTP server disconnected unexpectedly")
        return False
    except Exception as e:
        logger.error(f"Unexpected error sending email to {to_email}: {e}")
        return False