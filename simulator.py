"""
simulator.py
Utility to append, tamper, or delete lines in logs/system.log for testing.
Usage examples:
    python simulator.py append "2025-10-23 19:00:00 Test entry"
    python simulator.py tamper 2 "THIS LINE WAS TAMPERED"
    python simulator.py delete 3
"""

import sys
import os

LOG_FILE = "logs/system.log"

def append_line(text):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    print("Appended.")

def tamper_line(index, new_text):
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if index < 0 or index >= len(lines):
        print("Index out of range.")
        return
    lines[index] = new_text + "\n"
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print("Tampered line", index)

def delete_line(index):
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if index < 0 or index >= len(lines):
        print("Index out of range.")
        return
    del lines[index]
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print("Deleted line", index)

if __name__ == "__main__":
    if not os.path.exists(LOG_FILE):
        os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
        open(LOG_FILE, "w").close()

    if len(sys.argv) < 2:
        print("Usage: python simulator.py <append|tamper|delete> [args...]")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "append":
        text = " ".join(sys.argv[2:])
        append_line(text)
    elif cmd == "tamper":
        idx = int(sys.argv[2])
        new_text = " ".join(sys.argv[3:])
        tamper_line(idx, new_text)
    elif cmd == "delete":
        idx = int(sys.argv[2])
        delete_line(idx)
    else:
        print("Unknown command.")
