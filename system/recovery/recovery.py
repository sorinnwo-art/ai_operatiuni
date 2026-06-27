import os

def recovery():
    if not os.path.exists("audit_log.json"):
        with open("audit_log.json", "w") as f:
            f.write("[]")

    if not os.path.exists("backup"):
        os.mkdir("backup")

    if not os.path.exists("pdf_reports"):
        os.mkdir("pdf_reports")

    print("Auto-recovery complete.")

if __name__ == "__main__":
    recovery()
