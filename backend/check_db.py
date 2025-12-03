from app import app
from models import db, Email

with app.app_context():
    emails = Email.query.all()
    for e in emails:
        print(f"ID: {e.id}, From: {e.sender}, To: {e.receiver}, Subject: {e.subject}")

