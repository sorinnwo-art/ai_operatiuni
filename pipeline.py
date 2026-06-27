import requests
import signal
import json
import yagmail
import os
from datetime import datetime
from fpdf import FPDF

from audit.audit import log_error

TOKEN = "8617948176:AAEY3gnoEq3nnOTdegbmDcLTJXT5uXonOb4"
CHAT_ID = "6045299841"

EMAIL_SENDER = "emailultau@gmail.com"
EMAIL_PASSWORD = "parola_ta"
EMAIL_RECEIVER = "destinatar@gmail.com"

def send_telegram_alert(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

def send_telegram_image(image_path):
    url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
    files = {'photo': open(image_path, 'rb')}
    data = {'chat_id': CHAT_ID}
    requests.post(url, files=files, data=data)

def send_email_alert(subject, message):
    try:
        yag = yagmail.SMTP(EMAIL_SENDER, EMAIL_PASSWORD)
        yag.send(
            to=EMAIL_RECEIVER,
            subject=subject,
            contents=message
        )
    except Exception as e:
        log_error("email", e)

def timeout_handler(signum, frame):
    raise TimeoutError("Timeout la modul")

signal.signal(signal.SIGALRM, timeout_handler)

def safe_call(func, *args, retries=3, timeout=10):
    for i in range(retries):
        try:
            signal.alarm(timeout)
            result = func(*args)
            signal.alarm(0)
            return result
        except Exception as e:
            log_error(func.__name__, e)
            send_telegram_alert(f"Retry {i+1}/{retries} pentru {func.__name__}: {str(e)}")
    log_error(func.__name__, "Eșec final")
    send_telegram_alert(f"Eșec final la {func.__name__}")
    return None

from modul_colectare.colectare import collect_operational_data
from modul_monitorizare.monitorizare import detect_issues
from modul_decizie.decizie import decide

def save_pipeline_log(snapshot, issues, actions):
    entry = {
        "snapshot": snapshot,
        "issues": issues,
        "actions": actions
    }

    try:
        with open("pipeline_log.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(entry)

    with open("pipeline_log.json", "w") as f:
        json.dump(data, f, indent=2)

def backup_pipeline(snapshot, issues, actions):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"backup/backup_{timestamp}.json"

    backup_data = {
        "snapshot": snapshot,
        "issues": issues,
        "actions": actions,
        "timestamp": timestamp
    }

    with open(filename, "w") as f:
        json.dump(backup_data, f, indent=2)

def export_pdf(snapshot, issues, actions):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"pdf_reports/report_{timestamp}.pdf"

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Business Guardian AI - Raport Pipeline", ln=True)
    pdf.cell(200, 10, txt=f"Timestamp: {timestamp}", ln=True)

    pdf.ln(10)
    pdf.cell(200, 10, txt="Snapshot:", ln=True)
    pdf.multi_cell(0, 10, txt=json.dumps(snapshot, indent=2))

    pdf.ln(10)
    pdf.cell(200, 10, txt="Issues:", ln=True)
    pdf.multi_cell(0, 10, txt=json.dumps(issues, indent=2))

    pdf.ln(10)
    pdf.cell(200, 10, txt="Actions:", ln=True)
    pdf.multi_cell(0, 10, txt=json.dumps(actions, indent=2))

    pdf.output(filename)

def pipeline():
    send_telegram_alert("Business Guardian AI pornit 🧠💎")
    send_telegram_image("logo.svg")

    snapshot = safe_call(collect_operational_data)
    issues = safe_call(detect_issues, snapshot)
    actions = safe_call(decide, issues)

    save_pipeline_log(snapshot, issues, actions)
    backup_pipeline(snapshot, issues, actions)
    export_pdf(snapshot, issues, actions)

    send_email_alert("Business Guardian AI - Probleme detectate", str(issues))

    send_telegram_alert("✅ Business Guardian AI - Pipeline finalizat cu succes 💎")
    return actions

pipeline()
