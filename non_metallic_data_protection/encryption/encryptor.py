# encryption/encryptor.py

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os
from config import AES_KEY, AES_IV

def _validate_key_iv():
    if len(AES_KEY) != 32:
        raise ValueError("AES_KEY must be exactly 32 bytes for AES-256.")
    if len(AES_IV) != 16:
        raise ValueError("AES_IV must be exactly 16 bytes.")

def encrypt_file(input_path, output_path):
    _validate_key_iv()

    with open(input_path, 'rb') as f:
        plaintext = f.read()

    cipher = Cipher(algorithms.AES(AES_KEY), modes.CFB(AES_IV), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext) + encryptor.finalize()

    with open(output_path, 'wb') as f:
        f.write(ciphertext)

def decrypt_file(input_path, output_path):
    _validate_key_iv()

    with open(input_path, 'rb') as f:
        ciphertext = f.read()

    cipher = Cipher(algorithms.AES(AES_KEY), modes.CFB(AES_IV), backend=default_backend())
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    with open(output_path, 'wb') as f:
        f.write(plaintext)
