import logging
from  fastapi.routing import APIRouter
from fastapi import Request
from fastapi.responses import JSONResponse
from data_validation.input_data_validator import request_json_parser,custom_input_validator
from starlette import status
from propmt.property_scoring_prompt import get_property_profit_analysis_prompt
from ai_agent.property_scoring_agent import property_scoring_agent
from service.property_service import update_data_to_collection


property_profit_analysis_router = APIRouter(prefix="/v1/property",tags=["property-profit-potential"])


@property_profit_analysis_router.post("/profit-analysis")
async def get_property_profit_potential(request: Request)->JSONResponse:
    #step:1 parse the incoming input data
    parsing_result : dict = await request_json_parser(request)

    if not parsing_result.get("is_valid"):
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST,content={"message":"Invalid Json","data":None})
    else:
        required_input = ["reserve_price","price","address","pincode","city","state","property_type","property_id"]
        optional_input = ["property_price"]
        input_validation_result = custom_input_validator(request_input=parsing_result["data"],required_input=required_input,optional=True,optional_input=optional_input)

        if input_validation_result.get("is_field_missing"):
            message = input_validation_result.get("message")
            return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST,content={"message":message,"data":None})

        else:
            #step3: calling the agent to get the analysis
            validated_input_data = parsing_result.get("data")
            reserve_price = validated_input_data.get("reserve_price")
            price = validated_input_data.get("data")
            address = validated_input_data.get("address")
            pincode = validated_input_data.get("pincode")
            city = validated_input_data.get("city")
            state = validated_input_data.get("state")
            property_type = validated_input_data.get("property_type")
            property_id = int(validated_input_data.get("property_id"))

            #get the prompt using the input values
            property_profit_analysis_prompt = get_property_profit_analysis_prompt(address=address,reserve_price=reserve_price,property_price=price,pincode=pincode,city=city,state=state,property_type=property_type)

            #call the agent to get the analyzed data
            agent_response = await property_scoring_agent(property_profit_analysis_prompt)


            if agent_response.get("is_error"):#check for the errors
                return JSONResponse(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,content={"message":"Ai agent service unavailable","data":None})
            else:
                # save the agent result to the collection
                update_result = await update_data_to_collection(
                    database_connection=request.app.state.database_connection,
                    condition={"residentialDetail.propertyDetailId": property_id}, data=agent_response.get('data'),is_new_dict=True,dict_name="property_profit_analysis")
                if update_result.get("is_error"):
                    logging.error(update_result.get("data"))
                    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,content={"message":"Internal server error","data":None})
                return JSONResponse(status_code=status.HTTP_200_OK,content={"message":"Property profit analysis is successfull","data":agent_response.get("data")})



