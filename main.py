#server starting file
import os
import sys
from fastapi import FastAPI
import uvicorn
import logging
import dotenv
from controller.property_profit_analysis import property_profit_analysis_router
from database_config.database_connection import connect_to_mongodb
from contextlib import asynccontextmanager
dotenv.load_dotenv()
logging.basicConfig(level=logging.INFO)

@asynccontextmanager
async def initiate_app_startup(app: FastAPI):
    try:
        client_connection = connect_to_mongodb()
        database_ping = await client_connection.admin.command("ping")
        logging.info(f"Database ping: {database_ping}")
        app.state.database_connection = client_connection["Zbot"]
        yield
    except Exception as e:
        logging.error(e)
        sys.exit(1)

app = FastAPI(lifespan=initiate_app_startup)

app.include_router(property_profit_analysis_router)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port)








