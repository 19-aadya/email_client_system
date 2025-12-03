from flask import Blueprint, jsonify, request

folders_bp = Blueprint('folders', __name__)

# Example: get all folders
@folders_bp.route('/folders', methods=['GET'])
def get_folders():
    return jsonify({
        "message": "Folders fetched successfully",
        "folders": ["Inbox", "Sent", "Drafts", "Spam"]
    })

# Example: create a folder
@folders_bp.route('/folders', methods=['POST'])
def create_folder():
    data = request.json
    folder_name = data.get("name", "New Folder")
    
    return jsonify({
        "message": f"Folder '{folder_name}' created!",
        "created": folder_name
    })
