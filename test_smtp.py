import os
from dotenv import load_dotenv
import smtplib

load_dotenv('email_agent/.env')

host = os.getenv("MAILTRAP_HOST")
port = int(os.getenv("MAILTRAP_PORT", "587"))
print(f"Connecting to {host}:{port}")

try:
    server = smtplib.SMTP()
    server.set_debuglevel(1)
    server.connect(host, port)
    server.starttls()
    server.login(os.getenv("MAILTRAP_USERNAME"), os.getenv("MAILTRAP_PASSWORD"))
    print("SUCCESS")
    server.quit()
except Exception as e:
    print("ERROR:", e)
