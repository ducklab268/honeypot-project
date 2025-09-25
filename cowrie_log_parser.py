#!/usr/bin/env python3
import json
import time

LOGFILE = "/home/cowrie/cowrie/var/log/cowrie/cowrie.json"

def follow(file):
    file.seek(0, 2)  # Go to end of file
    while True:
        line = file.readline()
        if not line:
            time.sleep(0.5)
            continue
        yield line

def main():
    print("📡 Listening for Cowrie events... (Press Ctrl+C to stop)\n")
    with open(LOGFILE, "r") as f:
        loglines = follow(f)
        for line in loglines:
            try:
                log = json.loads(line.strip())
                event = log.get("eventid", "")
                ts = log.get("timestamp", "")
                src_ip = log.get("src_ip", "")
                user = log.get("username", "")
                pwd = log.get("password", "")
                msg = log.get("message", "")

                if event == "cowrie.login.failed":
                    print(f"[{ts}] ❌ Failed login from {src_ip} → User: '{user}' | Pass: '{pwd}'")
                elif event == "cowrie.login.success":
                    print(f"[{ts}] ✅ SUCCESS login from {src_ip} → User: '{user}' | Pass: '{pwd}'")
                elif event == "cowrie.session.connect":
                    print(f"[{ts}] 🔗 Connection opened from {src_ip}")
                elif event == "cowrie.session.closed":
                    print(f"[{ts}] 🔒 Session closed from {src_ip}")
                else:
                    print(f"[{ts}] 📜 {msg}")

            except Exception as e:
                print(f"⚠️ Error parsing line: {e}")

if __name__ == "__main__":
    main()
