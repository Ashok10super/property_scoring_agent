#server starting file
from fastapi import FastAPI
import uvicorn
import logging
from controller.property_profit_analysis import property_profit_analysis_router
from database_config.database_connection import connect_to_mongodb
from contextlib import asynccontextmanager
logging.basicConfig(level=logging.INFO)

@asynccontextmanager
async def initiate_app_startup(app: FastAPI):
    client_connection = connect_to_mongodb()
    database_ping = await client_connection.admin.command("ping")
    logging.info(f"Database ping: {database_ping}")
    app.state.database_connection = client_connection["Zbot"]
    try:
        yield
    finally:
        await client_connection.close()

app = FastAPI(lifespan=initiate_app_startup)

app.include_router(property_profit_analysis_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000,reload=True)








