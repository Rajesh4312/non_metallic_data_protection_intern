# config.py

# AES Configuration (must be 32 bytes for AES-256)
AES_KEY = b'12345678901234567890123456789012'  # exactly 32 bytes
AES_IV = b'1234567890123456'                  # exactly 16 bytes
 # <- 16 bytes

# Database connection
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'rajesh@2005',
    'database': 'data_protection'
}
