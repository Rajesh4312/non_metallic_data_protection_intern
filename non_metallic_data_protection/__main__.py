import os
from .migration.migrator import migrate_file
from .database.db_handler import insert_file_metadata, log_action
from .monitoring.watcher import start_monitoring
from .encryption.encryptor import decrypt_file
import threading

def main():
    print("1. Migrate and Secure File")
    print("2. Monitor Vault Folder (Real-Time)")
    print("3. Decrypt and Restore File")
    print("4. Exit")

    while True:
        choice = input("\nEnter your choice (1-4): ")

        if choice == '1':
            original_path = input("Enter full path of the file to secure: ").strip()
            if not os.path.exists(original_path):
                print("[❌] File not found.")
                continue

            result = migrate_file(original_path)  # we no longer pass 'storage'

            if result['status'] == 'success':
                insert_file_metadata(result['filename'], result['hash'], result['path'], uploaded_by='admin')
                log_action("admin", f"File migrated: {result['filename']}")
            else:
                print(f"[❌] Error: {result['message']}")

        elif choice == '2':
            print("[🟢] Starting real-time monitoring of storage folder...")
            # Ensure the storage folder is relative to the project
            storage_path = os.path.join(os.path.dirname(__file__), 'storage')
            monitor_thread = threading.Thread(target=start_monitoring, args=(storage_path, 'admin'), daemon=True)
            monitor_thread.start()
            input("Press Enter to stop monitoring...\n")

        elif choice == '3':
            enc_path = input("Enter full path of the encrypted file (.enc): ").strip()
            if not os.path.exists(enc_path):
                print("[❌] File not found.")
                continue

            # Ensure restored files are saved in the correct project folder
            proj_root = os.path.dirname(__file__)
            restored_dir = os.path.join(proj_root, 'restored')
            os.makedirs(restored_dir, exist_ok=True)

            original_name = os.path.basename(enc_path).replace('.enc', '')
            output_path = os.path.join(restored_dir, original_name)

            try:
                decrypt_file(enc_path, output_path)
                print(f"[✔] File decrypted and saved as: {output_path}")
                log_action("admin", f"File decrypted: {original_name}")
            except Exception as e:
                print(f"[❌] Decryption failed: {e}")

        elif choice == '4':
            print("[👋] Exiting. Stay secure!")
            break

        else:
            print("[⚠] Invalid choice. Please enter 1 to 4.")

if __name__ == '__main__':
    main()




