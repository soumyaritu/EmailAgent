import os
import requests

def send_email(to_email: str, subject: str, body: str) -> str:
    """
    Send email using Mailtrap HTTP API to bypass network SMTP restrictions.
    """
    
    api_token = os.getenv("MAILTRAP_API_TOKEN")
    inbox_id = os.getenv("MAILTRAP_INBOX_ID")
    sender_email = os.getenv("SENDER_EMAIL", "test@example.com")

    if not api_token or not inbox_id:
        return "❌ Mailtrap API credentials (Token/Inbox ID) are not configured."

    url = f"https://sandbox.api.mailtrap.io/api/send/{inbox_id}"
    
    payload = {
        "to": [{"email": to_email}],
        "from": {"email": sender_email, "name": "Agent Email"},
        "subject": subject,
        "text": body,
        "html": f"<p>{body.replace(chr(10), '<br>')}</p>"
    }
    
    headers = {
        "Api-Token": api_token,
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        
        if response.status_code == 200:
            return f"✅ Email captured successfully in Mailtrap inbox (To: {to_email})"
        else:
            return f"❌ Failed to send email (HTTP {response.status_code}): {response.text}"
            
    except Exception as e:
        return f"❌ Failed to send email: {str(e)}"