import os
from dotenv import load_dotenv

# Load from email_agent/.env
load_dotenv('email_agent/.env')

from email_agent.email_subagent.mailtrap_tool import send_email

print("Token:", os.getenv("MAILTRAP_API_TOKEN"))
print("Inbox:", os.getenv("MAILTRAP_INBOX_ID"))
result = send_email("recipient@example.com", "Test Subject via HTTP API", "Test Body via HTTP API")
print("Result:", result)
