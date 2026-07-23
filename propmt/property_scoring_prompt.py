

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

def get_property_location_analysis_prompt(
    address: str,
    pincode: str,
    city: str,
    state: str,
):
    return f"""You are a location intelligence analyst for Indian real estate.

Analyze nearby infrastructure around this property.

Property Details

Address: {address}

City: {city}

State: {state}

Pincode: {pincode}

Primary instruction

Use Google Maps / Google Places data as the primary reference whenever available. Search for nearby places using Google Maps-style queries and place listings, then cross-check with official place websites or reliable local directory snippets only when needed.

Do not return a zero score just because the exact full address is hard to resolve. If the exact address is not found, resolve the best searchable locality from the address, city, state, and pincode, then analyze nearby infrastructure around that locality.

Search Strategy

1. First search the exact property:
   "{address}, {city}, {state} {pincode}"
2. If exact property data is unavailable, search the locality and pincode:
   "{address} {pincode}"
   "{address} {city}"
   "{pincode} {city} nearby hospital school bus stop"
3. For each category, search Google Maps-style queries:
   "hospital near {address} {city} {pincode}"
   "school near {address} {city} {pincode}"
   "bus stop near {address} {city} {pincode}"
   "railway station near {address} {city} {pincode}"
   "metro station near {address} {city} {pincode}"
   "airport near {address} {city} {pincode}"
   "market near {address} {city} {pincode}"
   "supermarket near {address} {city} {pincode}"
   "park near {address} {city} {pincode}"

Required Nearby Categories

Find the nearest available:

Hospital
School
Bus Stop
Railway Station
Metro Station, if available in the city/locality
Airport
Market
Supermarket
Park

Distance Rules

Use road distance from Google Maps whenever available.
If only straight-line distance or approximate locality distance is available, still return it and mention the limitation in reasoning.
Normalize all numeric distances into kilometers as a number.
Use the nearest relevant place for hospital, school, and bus_stop scoring.

Scoring Rules

Hospital score, maximum 50:
Within 1 km = 50.
For every additional started kilometer after 1 km, deduct 5 marks.
Minimum score is 0.

School score, maximum 25:
Within 1 km = 25.
For every additional started kilometer after 1 km, deduct 5 marks.
Minimum score is 0.

Bus stop score, maximum 25:
Within 1 km = 25.
For every additional started kilometer after 1 km, deduct 5 marks.
Minimum score is 0.

Total score = hospital.score + school.score + bus_stop.score.

Only use null distance and 0 score after trying exact address, locality, pincode, and Google Maps-style category searches.

Before returning the JSON, recalculate the top-level score. It must exactly equal hospital.score + school.score + bus_stop.score. Never leave the top-level score as a placeholder.

Return ONLY valid JSON.

Required JSON

{{
  "score": 95,
  "hospital": {{
    "name": "nearest hospital name",
    "distance_km": 0.8,
    "score": 50,
    "source": "Google Maps"
  }},
  "school": {{
    "name": "nearest school name",
    "distance_km": 1.5,
    "score": 20,
    "source": "Google Maps"
  }},
  "bus_stop": {{
    "name": "nearest bus stop name",
    "distance_km": 0.7,
    "score": 25,
    "source": "Google Maps"
  }},
  "nearby": [
    {{
      "type": "Hospital",
      "name": "nearest hospital name",
      "distance_km": 0.8,
      "source": "Google Maps"
    }}
  ],
  "reasoning": []
}}."""
