import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import config

GMAIL_USERNAME = config.GMAIL_USERNAME
GMAIL_PASSWORD = config.GMAIL_APP_PASSWORD


def send_email(to_email: str, subject: str, body: str):
    msg = MIMEMultipart()
    msg['From'] = GMAIL_USERNAME
    msg['To'] = to_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_USERNAME, GMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Correo enviado exitosamente")
        return True   # 👈 ahora devuelve éxito
    except Exception as e:
        print(f"Error al enviar correo: {e}")
        return False  # 👈 devuelve fallo

def send_code_email(to_email: str, code: str):
    subject = "Código de verificación"
    body = f"Tu código de verificación es: {code}"
    if send_email(to_email, subject, body):
        return code
    return None
