from flask import Blueprint, request, jsonify

emails_bp = Blueprint('emails', __name__)

@emails_bp.route('', methods=['GET'])
def get_emails():
    return jsonify({
        "message": "Emails fetched successfully",
        "emails": []
    })

@emails_bp.route('/send', methods=['POST'])
def send_email():
    data = request.json
    return jsonify({
        "message": "Email send endpoint works!",
        "received_data": data
    })
