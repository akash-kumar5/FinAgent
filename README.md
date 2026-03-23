# Financial Insight Agent

AI-powered agent that analyzes companies and provides structured insights.

## Features
- Company analysis using LLM
- Structured JSON output
- CLI + API support
- Bindu-compatible agent

## Example Output
```json
 "company": "{company}",
        "sector": "e.g. IT Services / FMCG / Banking",
        "summary": "2-3 sentence overview of what the company does and its market position",

        "financials": {{
            "revenue_trend": "Growing / Stable / Declining",
            "margin_profile": "High / Medium / Low margins, brief note",
            "debt_level": "Debt-free / Low / Moderate / High",
            "pe_range": "approximate P/E range or 'N/A'",
            "roe": "Return on equity, approximate or 'N/A'"
        }},

        "strengths": ["...", "..."],
        "risks": ["...", "..."],

        "moat": "What protects this business from competition? Brand / switching costs / scale / IP / network effects / none",

        "industry_tailwinds": ["macro or sector trends that benefit this company"],

        "catalysts": ["upcoming events that could move the stock: earnings, contract wins, policy changes, product launches"],

        "management": "Brief assessment of management quality and track record",

        "peers": ["2-3 comparable companies"],

        "time_horizons": {{
            "short_term_1y": "Bullish / Bearish / Neutral — one line reason",
            "medium_term_3y": "Bullish / Bearish / Neutral — one line reason",
            "long_term_5y": "Bullish / Bearish / Neutral — one line reason"
        }},

        "confidence_score": "1-10, how confident are you in this analysis given available info",
        "data_warning": "Note any limitations — e.g. model knowledge cutoff, limited public data for private companies"
```

## Run Locally
```bash
pip install -r requirements.txt
python test_cli.py
```

## Run as agent
```bash
python main.py
```

## Built with Bindu

This agent is built using Bindu, enabling:
- Agent identity (DID)
- Network-ready deployment
- Future agent-to-agent interacti

## Tech Stack
- Bindu (agent infra & deployment)
- OpenRouter API
- Python