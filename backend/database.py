from models import db, User, Email, Folder
from werkzeug.security import generate_password_hash, check_password_hash
import json

class DatabaseHandler:
    """Handle all database operations"""
    
    @staticmethod
    def create_user(email, password, name=None):
        """Create a new user"""
        if User.query.filter_by(email=email).first():
            return None, "User already exists"
        
        user = User(
            email=email,
            password=generate_password_hash(password),
            name=name or email.split('@')[0]
        )
        db.session.add(user)
        db.session.commit()
        return user, None
    
    @staticmethod
    def authenticate_user(email, password):
        """Authenticate user"""
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            return user, None
        return None, "Invalid credentials"
    
    @staticmethod
    def send_email(sender_id, recipient_email, subject, body, attachments=None):
        """Send an email"""
        sender = User.query.get(sender_id)
        recipient = User.query.filter_by(email=recipient_email).first()
        
        if not recipient:
            # Create recipient if doesn't exist (external email)
            recipient, _ = DatabaseHandler.create_user(recipient_email, "external_user")
        
        email = Email(
            sender_id=sender_id,
            recipient_id=recipient.id,
            sender_email=sender.email,
            recipient_email=recipient_email,
            subject=subject,
            body=body,
            attachments=json.dumps(attachments) if attachments else None,
            folder='Sent'
        )
        
        # Also create inbox copy for recipient
        inbox_email = Email(
            sender_id=sender_id,
            recipient_id=recipient.id,
            sender_email=sender.email,
            recipient_email=recipient_email,
            subject=subject,
            body=body,
            attachments=json.dumps(attachments) if attachments else None,
            folder='Inbox'
        )
        
        db.session.add(email)
        db.session.add(inbox_email)
        db.session.commit()
        return email
    
    @staticmethod
    def get_emails(user_id, folder='Inbox'):
        """Get emails for a user in a specific folder"""
        user = User.query.get(user_id)
        if folder == 'Sent':
            emails = Email.query.filter_by(sender_id=user_id, folder='Sent').order_by(Email.timestamp.desc()).all()
        else:
            emails = Email.query.filter_by(recipient_id=user_id, folder=folder).order_by(Email.timestamp.desc()).all()
        return [email.to_dict() for email in emails]
    
    @staticmethod
    def update_email(email_id, **kwargs):
        """Update email properties"""
        email = Email.query.get(email_id)
        if email:
            for key, value in kwargs.items():
                if hasattr(email, key):
                    setattr(email, key, value)
            db.session.commit()
            return email
        return None
    
    @staticmethod
    def delete_email(email_id):
        """Delete an email"""
        email = Email.query.get(email_id)
        if email:
            db.session.delete(email)
            db.session.commit()
            return True
        return False
    
    @staticmethod
    def search_emails(user_id, query):
        """Search emails"""
        emails = Email.query.filter(
            db.or_(
                Email.subject.contains(query),
                Email.body.contains(query),
                Email.sender_email.contains(query)
            ),
            Email.recipient_id == user_id
        ).order_by(Email.timestamp.desc()).all()
        return [email.to_dict() for email in emails]
    
    @staticmethod
    def create_folder(user_id, folder_name):
        """Create a custom folder"""
        folder = Folder(user_id=user_id, name=folder_name)
        db.session.add(folder)
        db.session.commit()
        return folder
    
    @staticmethod
    def get_folders(user_id):
        """Get all folders for a user"""
        default_folders = ['Inbox', 'Sent', 'Starred', 'Trash', 'Archive']
        custom_folders = Folder.query.filter_by(user_id=user_id).all()
        return default_folders + [f.name for f in custom_folders]
