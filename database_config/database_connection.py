import os
import sys
import dotenv
from pymongo.asynchronous.mongo_client import AsyncMongoClient
from pymongo.errors import ConnectionFailure
dotenv.load_dotenv()
import logging
logging.basicConfig(level=logging.INFO)


def connect_to_mongodb():
    try:
        client = AsyncMongoClient(os.getenv("MONGODB_URI"),maxPoolSize=50,minPoolSize=5)
        return client
    except ConnectionFailure as e:
        logging.error(e)
        sys.exit()
