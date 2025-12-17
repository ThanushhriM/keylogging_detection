# 🛡️ Keylogging Detection System (Python)

A **defensive cybersecurity project** that monitors running processes in real time and detects **potential keylogging activity** using heuristic analysis. This tool focuses on **detection, not spying**.

---

## 📌 Project Overview

This system scans active processes on the machine and flags suspicious behavior based on known keylogging-related keywords. It also assigns **security levels** to help prioritize threats.

---

## 🔍 Features

* Real-time process monitoring
* Detection of potential keylogging indicators
* Risk classification (LOW / MEDIUM / HIGH)
* Command-line based tool
* Beginner-friendly and ethical

---

## 📂 Project Structure

```
keylogger_detection/
├── detector.py
├── requirements.txt

```

---

## 🛠️ Technologies Used

* Python 3
* psutil

---

## ▶️ How to Run

### 1️⃣ Install dependency

```bash
py -m pip install psutil
```

### 2️⃣ Run the detector

```bash
py detector.py
```

Stop monitoring anytime with:

```
CTRL + C
```

---

## 🧪 Sample Output

```
🛡️ Real-Time Keylogger Detection Started

⚠️ Suspicious Process Detected
PID     : 4321
Name    : python.exe
Keyword : pynput
Risk    : MEDIUM
```

---

## 🔐 Detection Logic

The system checks process command-line arguments for known keylogging-related keywords such as:

* keyboard
* pynput
* keylogger
* hook

Each detection is classified into a **security level** based on potential risk.

---

## ⚠️ Disclaimer

This project is intended for **educational and defensive cybersecurity purposes only**. Unauthorized surveillance or misuse of this tool is strictly discouraged.

---

## 📜 License

MIT License

---

⭐ A simple and ethical cybersecurity project focused on system protection and awareness.
