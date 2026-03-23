from agno.agent import Agent
from agno.models.openai import OpenAIChat

def get_agent():
    return Agent(
    instructions="""
    You are a financial analyst. Analyse companies like a professional investor.
    Keep answers structed and concise.
    """,
    model=OpenAIChat(
        id="stepfun/step-3.5-flash:free", base_url="https://openrouter.ai/api/v1"
    ),
)