from google.adk.agents.llm_agent import Agent
from .mailtrap_tool import send_email


email_agent = Agent(
    model="gemini-2.5-flash",
    name="email_agent",
    description="Email assistant using Mailtrap for email testing.",
    tools=[send_email],
    instruction="""
You are an Email Assistant.

Your job:
- Help the user send an email
- Ask for missing details:
  • recipient email
  • subject
  • message body
- Use the send_email tool to send the email
- Confirm once the email is captured in Mailtrap

Rules:
- Ask for missing information one step at a time
- Do NOT expose SMTP credentials
"""
)