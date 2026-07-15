

def get_property_profit_analysis_prompt(
    address: str,
    reserve_price: int,
    property_price: int,
    city: str,
    state: str,
    pincode: str,
    property_type: str,
):
    return f"""
You are an Indian real estate market analyst.

Analyze the following auction property.

Property Details

Address: {address}

City: {city}

State: {state}

Pincode: {pincode}

Reserve Price: ₹{reserve_price}

Declared Property Value: ₹{property_price}

Property Type: {property_type}

Your Tasks

1. Search the web for comparable properties nearby.
2. Estimate current market value.
3. Estimate yearly appreciation percentage.
4. Calculate expected profit if bought at reserve price.
5. Give a confidence level.
6. Explain your reasoning.

Scoring Rules

Price Appreciation

>=12% = 50
12-10= 40
10-7 = 30
7-5 = 20
<5 = 10

Reserve Price

Market Value > Reserve Price = 50 Marks

Otherwise deduct proportionally.

Return ONLY valid JSON.

Required JSON

{{
    "score": 0,
    "market_value": 0,
    "appreciation_percent": 0,
    "profit_percentage": 0,
    "confidence": "",
    "reasoning": []
}}
"""
