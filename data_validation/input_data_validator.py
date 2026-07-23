from fastapi.requests import Request
import json
from typing_extensions import Any


async def request_json_parser(request: Request)->dict[str,Any]:
    try:
        parsed_input = await request.json()

        return {"is_valid":True,"data":parsed_input}

    except json.JSONDecodeError as e:
        return {"is_valid":False,"data":None}


def custom_input_validator(request_input:dict,required_input:list,optional:bool=False,optional_input:list[str]=None)->dict[str,Any]:
    if not request_input or not isinstance(request_input, dict):
        return {"is_field_missing":True,"message":"Incorrect Payload"}
    else:
        optional_fields = set(optional_input or []) if optional else set()
        for key in required_input:
            if key in optional_fields:
                continue
            if key not in request_input:
                return {"is_field_missing":True,"message":f"Input field {key} missing"}
            elif request_input[key] in ("", None):
                return {"is_field_missing":True,"message":f"{key} cannot be empty"}
    return {"is_field_missing":False,"message":"Precondition passed"} #fall back
