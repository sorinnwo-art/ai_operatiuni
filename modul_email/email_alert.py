import yagmail

SENDER = "emailultau@gmail.com"
PASSWORD = "parola_ta_de_email"

def send_email_alert(subject, message):
    try:
        yag = yagmail.SMTP(SENDER, PASSWORD)
        yag.send(
            to="destinatar@gmail.com",
            subject=subject,
            contents=message
        )
        return "Email trimis"
    except Exception as e:
        return f"Eroare email: {str(e)}"
