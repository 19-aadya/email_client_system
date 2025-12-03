from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class User(db.Model):
    """User model"""
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    emails_sent = db.relationship('Email', foreign_keys='Email.sender_id', backref='sender', lazy=True)
    emails_received = db.relationship('Email', foreign_keys='Email.recipient_id', backref='recipient', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'name': self.name,
            'created_at': self.created_at.isoformat()
        }

class Email(db.Model):
    """Email model"""
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    recipient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    sender_email = db.Column(db.String(120), nullable=False)
    recipient_email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, nullable=False)
    attachments = db.Column(db.Text)  # JSON string of attachment filenames
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    read = db.Column(db.Boolean, default=False)
    starred = db.Column(db.Boolean, default=False)
    folder = db.Column(db.String(50), default='Inbox')
    
    def to_dict(self):
        return {
            'id': self.id,
            'from': self.sender_email,
            'to': self.recipient_email,
            'subject': self.subject,
            'body': self.body,
            'attachments': json.loads(self.attachments) if self.attachments else [],
            'timestamp': self.timestamp.isoformat(),
            'read': self.read,
            'starred': self.starred,
            'folder': self.folder
        }

class Folder(db.Model):
    """Custom folder model"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='folders')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'created_at': self.created_at.isoformat()
        }
