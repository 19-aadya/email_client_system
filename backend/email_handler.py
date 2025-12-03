import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

class EmailHandler:
    """Handle SMTP and IMAP operations"""
    
    def __init__(self, config):
        self.smtp_server = config.get("SMTP_SERVER")
        self.smtp_port = config.get("SMTP_PORT")
        self.imap_server = config.get("IMAP_SERVER")
        self.imap_port = config.get("IMAP_PORT")
    
    def send_email_smtp(self, from_addr, to_addr, subject, body, attachments=None, password=None):
        """
        Send email via SMTP (Demo mode - logs instead of sending)
        In production, uncomment SMTP code and provide real credentials
        """
        print(f"📧 [DEMO MODE] Email sent from {from_addr} to {to_addr}")
        print(f"Subject: {subject}")
        print(f"Body: {body[:50]}...")
        if attachments:
            print(f"Attachments: {attachments}")
        
        # Uncomment for real SMTP:
        # try:
        #     msg = MIMEMultipart()
        #     msg['From'] = from_addr
        #     msg['To'] = to_addr
        #     msg['Subject'] = subject
        #     msg.attach(MIMEText(body, 'plain'))
        #     
        #     if attachments:
        #         for filename in attachments:
        #             filepath = os.path.join('uploads', filename)
        #             with open(filepath, 'rb') as f:
        #                 part = MIMEBase('application', 'octet-stream')
        #                 part.set_payload(f.read())
        #                 encoders.encode_base64(part)
        #                 part.add_header('Content-Disposition', f'attachment; filename={filename}')
        #                 msg.attach(part)
        #     
        #     server = smtplib.SMTP(self.smtp_server, self.smtp_port)
        #     server.starttls()
        #     server.login(from_addr, password)
        #     server.send_message(msg)
        #     server.quit()
        #     return True, "Email sent successfully"
        # except Exception as e:
        #     return False, str(e)
        
        return True, "Email sent (demo mode)"
    
    def receive_emails_imap(self, email_addr, password):
        """
        Receive emails via IMAP (Demo mode)
        In production, implement real IMAP connection
        """
        print(f"📬 [DEMO MODE] Checking emails for {email_addr}")
        
        # Uncomment for real IMAP:
        # try:
        #     mail = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
        #     mail.login(email_addr, password)
        #     mail.select('inbox')
        #     
        #     status, messages = mail.search(None, 'ALL')
        #     email_ids = messages[0].split()
        #     
        #     emails = []
        #     for email_id in email_ids[-10:]:  # Get last 10 emails
        #         status, msg_data = mail.fetch(email_id, '(RFC822)')
        #         # Parse email here
        #         emails.append(parsed_email)
        #     
        #     mail.close()
        #     mail.logout()
        #     return emails, None
        # except Exception as e:
        #     return None, str(e)
        
        return [], None
