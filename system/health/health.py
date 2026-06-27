import os

def health_check():
    return {
        "dashboard": os.path.exists("dashboard/app.py"),
        "pipeline": os.path.exists("pipeline.py"),
        "backup": os.path.exists("backup"),
        "pdf_reports": os.path.exists("pdf_reports"),
        "audit_log": os.path.exists("audit_log.json"),
        "config": os.path.exists("system/config/config.json")
    }
