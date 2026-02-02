import os
import hashlib
import time
import json

LOG_FILE = os.path.join("logs", "system.log")
HASH_STORE = "hash_store.json"
POLL_INTERVAL = 5

def compute_file_hash(file_path):
    hash_obj = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            hash_obj.update(chunk)
    return hash_obj.hexdigest()

def initialize_hash_store():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            f.write("")
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except UnicodeDecodeError:
        with open(LOG_FILE, "r", encoding="latin-1") as f:
            lines = f.readlines()
    hashes = {}
    for idx, line in enumerate(lines):
        hashes[str(idx)] = hashlib.sha256(line.encode("utf-8", errors="ignore")).hexdigest()
    with open(HASH_STORE, "w") as f:
        json.dump(hashes, f)

def check_tampering():
    if not os.path.exists(HASH_STORE):
        initialize_hash_store()
    with open(HASH_STORE, "r") as f:
        stored_hashes = json.load(f)
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except UnicodeDecodeError:
        with open(LOG_FILE, "r", encoding="latin-1") as f:
            lines = f.readlines()
    tampered = False
    for idx, line in enumerate(lines):
        current_hash = hashlib.sha256(line.encode("utf-8", errors="ignore")).hexdigest()
        if str(idx) not in stored_hashes:
            print(f"[+] New line added: {line.strip()}")
            stored_hashes[str(idx)] = current_hash
        elif stored_hashes[str(idx)] != current_hash:
            print(f"[!] Tampering detected at line {idx + 1}: {line.strip()}")
            tampered = True
            stored_hashes[str(idx)] = current_hash
    if tampered:
        with open("tamper_log.txt", "a") as log:
            log.write(f"TAMPER DETECTED at {time.ctime()}\n")
    with open(HASH_STORE, "w") as f:
        json.dump(stored_hashes, f)

def main():
    print("Log Tamper Detector Running...")
    if not os.path.exists(HASH_STORE):
        initialize_hash_store()
    while True:
        check_tampering()
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
