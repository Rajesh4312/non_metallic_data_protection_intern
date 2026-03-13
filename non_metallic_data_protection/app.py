from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from encryption.encryptor import encrypt_file, decrypt_file
from hashlib import sha256

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
RESTORE_FOLDER = "restored"
STORAGE_FOLDER = "storage"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESTORE_FOLDER, exist_ok=True)
os.makedirs(STORAGE_FOLDER, exist_ok=True)

def calculate_hash(file_path):
    hasher = sha256()
    with open(file_path, 'rb') as f:
        while chunk := f.read(4096):
            hasher.update(chunk)
    return hasher.hexdigest()

@app.route('/encrypt', methods=['POST'])
def encrypt():
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files['file']
    filename = file.filename
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    enc_path = os.path.join(STORAGE_FOLDER, filename + ".enc")
    encrypt_file(file_path, enc_path)

    file_hash = calculate_hash(enc_path)

    return jsonify({
        "message": "Encrypted successfully",
        "path": enc_path,
        "hash": file_hash
    }), 200

@app.route('/decrypt', methods=['POST'])
def decrypt():
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files['file']
    filename = file.filename.replace(".enc", "")
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    output_path = os.path.join(RESTORE_FOLDER, filename)
    decrypt_file(file_path, output_path)

    return jsonify({
        "message": "Decrypted successfully",
        "path": f"restored/{filename}"  # ✅ return relative path
    }), 200

# ✅ Route to serve decrypted files for download
@app.route('/restored/<path:filename>', methods=['GET'])
def download_decrypted_file(filename):
    return send_from_directory(RESTORE_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
