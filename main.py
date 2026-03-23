from bindu.penguin.bindufy import bindufy
from app.agent import get_agent
from app.handler import handler

config = {
    "author": "akash_baddie",
    "name": "financial_insight_agent",
    "description": "Analyzes companies and gives investment insights",
    "deployment": {
        "url": "http://localhost:3773",
        "expose": True,  # keep false for now
    },
}

# test_input = [{"role": "user", "content": "TCS"}]
# print("TEST OUTPUT:", handler(test_input))
bindufy(config, handler)
