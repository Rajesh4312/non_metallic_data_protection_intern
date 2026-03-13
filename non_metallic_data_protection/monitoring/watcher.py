# monitoring/watcher.py

import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from ..database.db_handler import log_action



class StorageWatcher(FileSystemEventHandler):
    def __init__(self, user='system'):
        self.user = user

    def on_created(self, event):
        if not event.is_directory:
            filename = os.path.basename(event.src_path)
            print(f"[+] File Created: {filename}")
            log_action(self.user, f"File created: {filename}")

    def on_deleted(self, event):
        if not event.is_directory:
            filename = os.path.basename(event.src_path)
            print(f"[-] File Deleted: {filename}")
            log_action(self.user, f"File deleted: {filename}")

    def on_modified(self, event):
        if not event.is_directory:
            filename = os.path.basename(event.src_path)
            print(f"[*] File Modified: {filename}")
            log_action(self.user, f"File modified: {filename}")

def start_monitoring(folder='storage', user='system'):
    print(f"[👁️‍🗨️] Monitoring folder: {folder}")
    event_handler = StorageWatcher(user)
    observer = Observer()
    observer.schedule(event_handler, path=folder, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
