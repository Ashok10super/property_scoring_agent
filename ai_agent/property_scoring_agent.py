import json
from typing import Any
import httpx
from dotenv import load_dotenv
import os
from config.agent_api_endpoints import AGENT_ENDPOINT
load_dotenv(override=True)

async def property_scoring_agent(prompt:str) -> dict[str, Any]:
    try:
        headers = {
            "Authorization": f"Bearer {os.getenv("PERPLEXITY_API_KEY")}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "sonar",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an expert Indian real estate valuation AI. "
                        "When asked for location analysis, prioritize Google Maps "
                        "or Google Places-style place listings for nearby amenities "
                        "and road distances. Always return valid JSON only."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2
        }
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                url=AGENT_ENDPOINT,
                headers=headers,
                json=payload
            )

            response.raise_for_status()

            data = response.json()

            content = data["choices"][0]["message"]["content"]

            analyzed_content = json.loads(content)

            return {"is_error":False,"data":analyzed_content}
    except httpx.NetworkError as err:
        return {"is_error": True, "data": "Network Error"}
