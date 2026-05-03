from google.adk.agents.llm_agent import Agent
from email_agent.email_subagent.email_subagent import email_agent


root_agent = Agent(
    model="gemini-2.5-flash",
    name="email_root_agent",
    description="Root agent for handling email requests.",
    instruction="""
You are an Email Coordinator.

Routing:
- If the user wants to send or email someone → use email_agent
- If request is not email-related, say you only handle emails
""",
    sub_agents=[email_agent]
)
