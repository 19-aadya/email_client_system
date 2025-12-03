from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from config import Config
from models import db, User, Email
from database import DatabaseHandler
from email_handler import EmailHandler
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Initialize database
db.init_app(app)

# Initialize email handler
email_handler = EmailHandler(app.config)

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('database', exist_ok=True)

with app.app_context():
    db.create_all()
    # Create demo users
    if not User.query.filter_by(email='demo@email.com').first():
        DatabaseHandler.create_user('demo@email.com', 'demo123', 'Demo User')
        DatabaseHandler.create_user('john@company.com', 'john123', 'John Doe')
        DatabaseHandler.create_user('sarah@design.com', 'sarah123', 'Sarah Smith')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']
# ============================================================================
# API ROUTES
# ============================================================================

@app.route('/api/auth/login', methods=['POST'])
def login():
    """User login endpoint"""
    data = request.json
    user, error = DatabaseHandler.authenticate_user(data['email'], data['password'])
    
    if error:
        return jsonify({'error': error}), 401
    
    return jsonify({
        'success': True,
        'user': user.to_dict()
    })

@app.route('/api/auth/register', methods=['POST'])
def register():
    """User registration endpoint"""
    data = request.json
    user, error = DatabaseHandler.create_user(
        data['email'],
        data['password'],
        data.get('name')
    )
    
    if error:
        return jsonify({'error': error}), 400
    
    return jsonify({
        'success': True,
        'user': user.to_dict()
    })

@app.route('/api/emails', methods=['GET'])
def get_emails():
    """Get emails for a folder"""
    user_id = request.args.get('user_id', type=int)
    folder = request.args.get('folder', 'Inbox')
    
    emails = DatabaseHandler.get_emails(user_id, folder)
    return jsonify({'emails': emails})

@app.route('/api/emails/send', methods=['POST'])
def send_email():
    """Send an email"""
    data = request.json
    user_id = data['user_id']
    
    # Handle file uploads
    attachments = []
    if 'attachments' in request.files:
        files = request.files.getlist('attachments')
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                attachments.append(filename)
    
    email = DatabaseHandler.send_email(
        user_id,
        data['to'],
        data['subject'],
        data['body'],
        attachments
    )
    
    # Send via SMTP (demo mode)
    user = User.query.get(user_id)
    email_handler.send_email_smtp(
        user.email,
        data['to'],
        data['subject'],
        data['body'],
        attachments
    )
    
    return jsonify({
        'success': True,
        'email': email.to_dict()
    })

@app.route('/api/emails/<int:email_id>', methods=['PUT'])
def update_email(email_id):
    """Update email (mark as read, star, move to folder)"""
    data = request.json
    email = DatabaseHandler.update_email(email_id, **data)
    
    if email:
        return jsonify({'success': True, 'email': email.to_dict()})
    return jsonify({'error': 'Email not found'}), 404

@app.route('/api/emails/<int:email_id>', methods=['DELETE'])
def delete_email(email_id):
    """Delete an email"""
    success = DatabaseHandler.delete_email(email_id)
    
    if success:
        return jsonify({'success': True})
    return jsonify({'error': 'Email not found'}), 404

@app.route('/api/emails/search', methods=['GET'])
def search_emails():
    """Search emails"""
    user_id = request.args.get('user_id', type=int)
    query = request.args.get('q', '')
    
    emails = DatabaseHandler.search_emails(user_id, query)
    return jsonify({'emails': emails})

@app.route('/api/folders', methods=['GET'])
def get_folders():
    """Get all folders"""
    user_id = request.args.get('user_id', type=int)
    folders = DatabaseHandler.get_folders(user_id)
    return jsonify({'folders': folders})

@app.route('/api/folders', methods=['POST'])
def create_folder():
    """Create a new folder"""
    data = request.json
    folder = DatabaseHandler.create_folder(data['user_id'], data['name'])
    return jsonify({
        'success': True,
        'folder': folder.to_dict()
    })

@app.route('/api/attachments/<filename>')
def download_attachment(filename):
    """Download attachment"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/demo/populate', methods=['POST'])
def populate_demo_data():
    """Populate with demo emails"""
    user_id = request.json.get('user_id')
    user = User.query.get(user_id)
    
    # Create demo emails
    demo_emails = [
        {
            'from': 'john@company.com',
            'subject': 'Project Update - Q4 2024',
            'body': 'Hi team,\n\nI wanted to share the latest updates on our Q4 project...'
        },
        {
            'from': 'sarah@design.com',
            'subject': 'Design Review Meeting',
            'body': 'Hello,\n\nJust a reminder about our design review meeting...'
        }
    ]
    
    for email_data in demo_emails:
        sender = User.query.filter_by(email=email_data['from']).first()
        if sender:
            DatabaseHandler.send_email(
                sender.id,
                user.email,
                email_data['subject'],
                email_data['body']
            )
    
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)