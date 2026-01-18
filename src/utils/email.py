import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from src.config.setting import settings
from src.utils.date import formatDate
from src.utils.currency import formatRupiah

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

async def send_reset_password_email(to_email: str, token: str) -> bool:
    """Send reset password email with HTML template and error handling"""

    if not to_email or not token:
        logger.error("Email or token is missing")
        return False

    subject = "Reset Password Anda - RecruitmentJobs"
    reset_link = f"{settings.FRONTEND_URL}/reset-password/?token={token}"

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
            <!-- Header -->
            <div style="height: 4px; background: linear-gradient(90deg, #e53935 0%, #ef5350 100%);"></div>
            
            <!-- Main content -->
            <div style="padding: 40px 30px; text-align: center;">
                
                <h1 style="color: #e53935; font-size: 26px; font-weight: 700; margin-bottom: 10px;">
                    Reset Password
                </h1>
                
                <p style="color: #666; font-size: 16px; margin-bottom: 30px;">
                    Kami menerima permintaan untuk mereset password akun Anda di<br>
                    <strong>RecruitmentJobs</strong>
                </p>

                <!-- Icon -->
                <div style="margin: 30px 0;">
                    <div style="width: 140px; height: 120px; margin: 0 auto;
                                background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%);
                                border-radius: 15px; display: flex; align-items: center;
                                justify-content: center; border: 3px solid #e53935;">
                        <div style="font-size: 42px;">🔐</div>
                    </div>
                </div>

                <p style="color: #555; font-size: 15px; line-height: 1.6; margin-bottom: 30px;">
                    Klik tombol di bawah ini untuk mengatur ulang password Anda.
                </p>

                <!-- CTA -->
                <div style="margin: 40px 0;">
                    <a href="{reset_link}"
                       style="display: inline-block;
                              padding: 15px 40px;
                              background: linear-gradient(135deg, #e53935 0%, #d32f2f 100%);
                              color: white;
                              text-decoration: none;
                              border-radius: 8px;
                              font-weight: 600;
                              font-size: 16px;
                              box-shadow: 0 4px 12px rgba(229, 57, 53, 0.35);">
                        Reset Password
                    </a>
                </div>

                <!-- Security notice -->
                <div style="margin-top: 30px; padding: 15px;
                            border-left: 4px solid #ff9800; background-color: #fff8e1;">
                    <p style="margin: 0; font-size: 12px; color: #e65100; text-align: left;">
                        <strong>⚠️ Keamanan:</strong><br>
                        • Link ini hanya berlaku selama <strong>15 menit</strong><br>
                        • Jika Anda tidak meminta reset password, abaikan email ini<br>
                        • Jangan bagikan link ini kepada siapa pun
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
                    Ini adalah email otomatis, mohon jangan membalas.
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

        logger.info(f"Reset password email sent successfully to {to_email}")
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
        logger.error(f"Unexpected error sending reset password email to {to_email}: {e}")
        return False

async def send_interview_schedule_email(
    to_email: str,
    job_title: str,
    fullname: str,
    interview_link: str,
    interview_date: str,
    interview_time: str,
    Agenda: str
) -> bool:
    
    if not to_email or not interview_link or not interview_date or not interview_time:
        logger.error("Email or interview details are missing")
        return False
    
    interview_date_fmt = formatDate(interview_date)
    
    subject = f"Undangan Wawancara - {job_title} - PT. Cybers Blitz Nusantara"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
        
        <p>Kepada {fullname}</p>

        <p>
            Terima kasih atas minat Anda untuk melamar pada posisi <strong>{job_title}</strong> di <strong>PT. Cybers Blitz Nusantara</strong>. 
            Kami telah meninjau lamaran Anda dan kami terkesan dengan latar belakang serta pengalaman Anda sejauh ini.
            Dengan senang hati kami informasikan bahwa Anda telah lolos ke tahap berikutnya dalam proses seleksi, 
            yaitu wawancara online.
        </p>

        <p>Detail Wawancara Anda:</p>
        <ul>
            <li>Agenda: {Agenda}</li>
            <li>Tanggal: {interview_date_fmt}</li>
            <li>Waktu: {interview_time} WIB</li>
            <li>Link Wawancara: <a href="{interview_link}">{interview_link}</a></li>
        </ul>

        <p>
            Kami mengharapkan Anda dapat hadir sesuai waktu yang telah ditentukan. 
            Untuk memastikan sesi wawancara berjalan lancar, mohon pastikan koneksi internet stabil 
            dan Anda berada di tempat yang kondusif. Anda disarankan untuk bergabung ke ruang Zoom 
            setidaknya <strong>10 menit sebelum jadwal dimulai</strong>.
        </p>

        <p>
            Jika Anda membutuhkan bantuan atau memiliki pertanyaan terkait proses wawancara, 
            jangan ragu untuk menghubungi tim kami melalui email: 
            <a href="mailto:support@cybersblitz.com">support@cybersblitz.com</a>.
        </p>

        <p>
            Terima kasih atas waktu dan upaya Anda dalam menjalani proses seleksi ini. 
            Kami berharap Anda dapat menunjukkan yang terbaik pada sesi wawancara nanti.
        </p>

        <p>Salam hormat,<br>
        <strong>HRD PT. Cybers Blitz Nusantara</strong></p>

    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"PT. Cybers Blitz Nusantara <{settings.MAIL_USERNAME}>"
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
    job_title: str,
    fullname: str,
    interview_link: str,
    interview_date: str,
    interview_time: str,
    Agenda: str
) -> bool:

    if not to_email or not interview_link or not interview_date or not interview_time:
        logger.error("Missing interview reschedule details")
        return False
    
    interview_date_fmt = formatDate(interview_date)

    subject = f"Perubahan Jadwal Wawancara - {job_title} - PT. Cybers Blitz Nusantara"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
        
        <p>Kepada {fullname}</p>

        <p>
            Kami ingin memberitahukan bahwa jadwal wawancara Anda untuk posisi 
            <strong>{job_title}</strong> telah mengalami <strong>perubahan</strong>.
        </p>

        <p>Jadwal Wawancara Terbaru:</p>
        <ul>
            <li>Agenda: {Agenda}</li>
            <li>Tanggal Baru:{interview_date_fmt}</li>
            <li>Waktu Baru:</strong> {interview_time} WIB</li>
            <li>Link Wawancara:</strong> <a href="{interview_link}">{interview_link}</a></li>
        </ul>

        <p>
            Mohon pastikan Anda hadir sesuai jadwal terbaru tersebut. 
            Apabila Anda memiliki kendala atau perlu melakukan penjadwalan ulang kembali, 
            silakan hubungi tim HR kami.
        </p>

        <p>
            Jika ada pertanyaan, Anda dapat menghubungi kami melalui email: 
            <a href="mailto:support@cybersblitz.com">support@cybersblitz.com</a>.
        </p>

        <p>Salam hormat,<br>
        <strong>HRD PT. Cybers Blitz Nusantara</strong></p>

    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"PT. Cybers Blitz Nusantara <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())

        logger.info(f"Reschedule interview email sent successfully to {to_email}")
        return True

    except Exception as e:
        logger.error(f"Error sending reschedule email to {to_email}: {e}")
        return False

async def send_cancellation_email(
    to_email: str,
    job_title: str,
    fullname: str,
) -> bool:
    
    if not to_email:
        logger.error("Email is missing")
        return False
    
    subject = f"Pembatalan Wawancara - {job_title} - PT. Cybers Blitz Nusantara"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
        
        <p>Kepada {fullname}</p>

        <p>
            Kami ingin  memberitahukan bahwa wawancara Anda untuk posisi 
            <strong>{job_title}</strong> di <strong>PT. Cybers Blitz Nusantara</strong> 
            telah dibatalkan untuk sementara waktu. 
        </p>

        <p>Salam hormat,<br>
        <strong>HRD PT. Cybers Blitz Nusantara</strong></p>

    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"PT. Cybers Blitz Nusantara <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())
        
        logger.info(f"Cancellation email sent successfully to {to_email}")
        return True

    except Exception as e:
        logger.error(f"Error sending cancellation email to {to_email}: {e}")
        return False 

async def send_application_rejection_email(
    to_email: str,
    job_title: str,
    fullname: str,
    reason_rejection: str
) -> bool:
    
    if not to_email or not reason_rejection:
        logger.error("Email or rejection reason is missing")
        return False
    
    subject = f"Hasil Lamaran Anda - {job_title} - PT. Cybers Blitz Nusantara"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
        
        <p>Kepada {fullname}</p>

        <p>
            Terima kasih telah meluangkan waktu untuk melamar posisi 
            <strong>{job_title}</strong> di <strong>PT. Cybers Blitz Nusantara</strong>.
            Kami menghargai minat dan usaha Anda dalam mengikuti proses rekrutmen kami.
            Setelah mempertimbangkan dengan seksama, kami menyesal untuk memberitahukan bahwa kami belum dapat 
            melanjutkan lamaran Anda pada tahap ini.
        </p>

        <p><strong>Alasan Penolakan:</strong>{reason_rejection}</p>

        <p>
            Keputusan ini bukan berarti kemampuan Anda kurang, namun lebih kepada kecocokan profil 
            dengan kebutuhan posisi saat ini. Kami tetap melihat Anda sebagai kandidat potensial dan 
            sangat mendorong Anda untuk melamar kembali di kesempatan berikutnya.
        </p>

        <p>
            Terima kasih atas minat Anda terhadap perusahaan kami. 
            Kami doakan Anda sukses dalam perjalanan karier Anda ke depan.
        </p>

        <p>Salam hormat,<br>
        <strong>HRD PT. Cybers Blitz Nusantara</strong></p>

    </body>
    </html>
    """

    try:
        msg = MIMEText(html_body, "html")
        msg["Subject"] = subject
        msg["From"] = f"PT. Cybers Blitz Nusantara <{settings.MAIL_USERNAME}>"
        msg["To"] = to_email

        with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30) as server:
            server.starttls()
            server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
            server.sendmail(settings.MAIL_USERNAME, [to_email], msg.as_string())
        
        logger.info(f"Rejection email sent successfully to {to_email}")
        return True

    except Exception as e:
        logger.error(f"Error sending rejection email to {to_email}: {e}")
        return False
    
async def send_offer_email(
    to_email: str,
    fullname: str,
    job_title: str,
    department: str,
    position: str,
    status_work: str,
    start_date: str,
    salary: str,
    confirm_deadline: str
) -> bool:

    if not to_email or not fullname or not job_title:
        logger.error("Missing required offer details")
        return False

    start_date_fmt = formatDate(start_date)
    confirm_deadline_fmt = formatDate(confirm_deadline)
    salary_fmt = formatRupiah(salary)


    subject = f"Tawaran Kerja - {job_title} - PT. Cybers Blitz Nusantara"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">

        <p>Kepada <strong>{fullname}</strong>,</p>

        <p>
            Selamat! Kami dengan senang hati menginformasikan bahwa Anda telah terpilih 
            untuk bergabung bersama <strong>PT. Cybers Blitz Nusantara</strong>. 
            Setelah melalui proses seleksi dan evaluasi, kami percaya bahwa kemampuan 
            dan pengalaman Anda sesuai dengan kebutuhan perusahaan.
        </p>

        <p><strong>Berikut adalah rincian penawaran kerja dari kami:</strong></p>

        <ul>
            <li>Deparment: {department}</li>
            <li>Posisi: {position}</li>
            <li>Status Kerja: {status_work}</li>
            <li>Tanggal Mulai: {start_date_fmt}</li>
            <li>Gaji: Rp.{salary_fmt} per bulan</li>
        </ul>

        <p>
            Kami berharap Anda dapat memberikan konfirmasi penerimaan penawaran ini 
            paling lambat <strong>{confirm_deadline_fmt}</strong> dengan melakukan konfirmasi 
            melalui website rekrutmen kami.
        </p>

        <p>
            Apabila Anda memiliki pertanyaan terkait rincian penawaran ini, 
            jangan ragu untuk menghubungi tim HRD kami. Kami dengan senang hati akan membantu.
        </p>

        <p>
            Terima kasih, dan kami menantikan kehadiran Anda sebagai bagian dari 
            <strong>PT. Cybers Blitz Nusantara</strong>.
        </p>

        <p>Salam hormat,<br>
        <strong>HRD PT. Cybers Blitz Nusantara</strong></p>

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

        logger.info(f"Offer email sent successfully to {to_email}")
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
        logger.error(f"Unexpected error sending offer email to {to_email}: {e}")
        return False
    