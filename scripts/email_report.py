import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def send_daily_report(email, password, recipient):
    """Envia relatório automático"""
    subject = f"Relatório Diário - {datetime.now().strftime('%d/%m/%Y')}"
    body = "Processamento concluído com sucesso! ✅"
    
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = email
    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(email, password)
        server.sendmail(email, recipient, msg.as_string())
    
    print(f"📧 Email enviado para {recipient}")

if __name__ == "__main__":
    email = os.getenv("EMAIL")
    password = os.getenv("EMAIL_PASSWORD")
    recipient = os.getenv("RECIPIENT_EMAIL")
    
    send_daily_report(email, password, recipient)