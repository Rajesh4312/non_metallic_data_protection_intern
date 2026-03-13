import os
import hashlib
from ..encryption.encryptor import encrypt_file
from ..config import AES_KEY

def calculate_hash(file_path):
    hasher = hashlib.sha256()
    with open(file_path, 'rb') as f:
        while chunk := f.read(4096):
            hasher.update(chunk)
    return hasher.hexdigest()

def migrate_file(original_path, _ignored_storage_path=None):
    try:
        # Always store files in project-level 'storage/' folder
        proj_root = os.path.dirname(os.path.dirname(__file__))  # go up from /migration
        storage_dir = os.path.join(proj_root, 'storage')
        os.makedirs(storage_dir, exist_ok=True)

        # Extract filename
        filename = os.path.basename(original_path)
        final_path = os.path.join(storage_dir, filename + '.enc')

        # Encrypt directly into storage
        encrypt_file(original_path, final_path)

        # Calculate hash
        file_hash = calculate_hash(final_path)

        print(f"[✔] File migrated and encrypted successfully as {final_path}")
        print(f"[🔐] SHA256 Hash: {file_hash}")

        return {
            'status': 'success',
            'path': final_path,
            'hash': file_hash,
            'filename': filename
        }

    except Exception as e:
        print(f"[❌] Migration failed: {e}")
        return {'status': 'error', 'message': str(e)}
