#server starting file
from fastapi import FastAPI
import uvicorn
from controller.property_profit_analysis import property_profit_analysis_router


app = FastAPI()

app.include_router(property_profit_analysis_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000,reload=True)








