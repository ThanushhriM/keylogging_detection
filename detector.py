import psutil
import time
from datetime import datetime

SECURITY_LEVELS = {
    "keyboard": "LOW",
    "pynput": "MEDIUM",
    "hook": "HIGH",
    "keylogger": "HIGH"
}

SCAN_INTERVAL = 5  # seconds

def scan_processes():
    detected = False

    for process in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline_list = process.info['cmdline']
            if not cmdline_list:
                continue

            cmdline = " ".join(cmdline_list).lower()

            for keyword, level in SECURITY_LEVELS.items():
                if keyword in cmdline:
                    detected = True
                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    print("⚠️ Suspicious Process Detected")
                    print(f"Time    : {timestamp}")
                    print(f"PID     : {process.info['pid']}")
                    print(f"Name    : {process.info['name']}")
                    print(f"Keyword : {keyword}")
                    print(f"Risk    : {level}\n")

        except (psutil.AccessDenied, psutil.NoSuchProcess):
            continue

    if not detected:
        print("✅ System clean — no keylogging activity detected.")

def monitor():
    print("🛡️ Real-Time Keylogger Detection Started\n")
    try:
        while True:
            scan_processes()
            time.sleep(SCAN_INTERVAL)
            print("-" * 50)
    except KeyboardInterrupt:
        print("\n🛑 Monitoring stopped by user.")

if __name__ == "__main__":
    monitor()
