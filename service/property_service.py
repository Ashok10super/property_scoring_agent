import logging
from pymongo.asynchronous.database import AsyncDatabase
import pymongo.errors as database_errors
logging.basicConfig(level=logging.INFO)

async def insert_data_to_collection(database_connection:AsyncDatabase,data:dict):
    try:
        collection = database_connection['baaknet']
        await collection.insert_one(data)
        logging.info(f"Inserted data into collection {collection}")
        return {"is_error":False,"data":data}

    except database_errors.PyMongoError as error:
        logging.error(error)
        return {"is_error":True,"data":error}
    except Exception as error:
        logging.error(error)
        return {"is_error":True,"data":error}

async def update_data_to_collection(database_connection:AsyncDatabase,data:dict,condition:dict,is_new_dict=False,dict_name:str=None):
    try:
        collection = database_connection['baanknet']
        if is_new_dict:
            if not dict_name:
                return {"is_error":True,"data":"dict_name is required when is_new_dict is True"}
            update_result =  await collection.update_one(condition,{"$set":{dict_name:data}})
        else:
            update_result = await collection.update_one(condition,{"$set":data})
        logging.info(
            "Updated collection matched=%s modified=%s did_upsert=%s",
            update_result.matched_count,
            update_result.modified_count,
            update_result.did_upsert,
        )
        return {"is_error":False,"data":data}
    except database_errors.PyMongoError as error:
        logging.error(error)
        return {"is_error":True,"data":error}
    except Exception as error:
        logging.error(error)
        return {"is_error":True,"data":error}
