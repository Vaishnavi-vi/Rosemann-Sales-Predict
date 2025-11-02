from fastapi import FastAPI
from fastapi.responses import JSONResponse
import pickle
import pandas as pd
from pathlib import Path
from main.schema.user_input import user_input
from main.schema.model import predict, model


app=FastAPI()

@app.get("/")
def view():
    return {"message":"This is about Sales forecasting"}

@app.get("/health")
def health_check():
    return {"status":"ok",
            "model_loaded":model is not None}
      
        
@app.post("/predict")
def predict_sales(data:user_input):
    
    user_input={"Date":data.Date,
                "Store":data.Store,
                "Open":data.Open,
                "Promo":data.Promo,
                "StoreType":data.StoreType,
                "StateHoliday":data.StateHoliday,
                "SchoolHoliday":data.SchoolHoliday,
                "Assortment":data.Assortment,
                "CompetitionDistance":data.CompetitionDistance,
                "CompetitionOpenSinceMonth":data.CompetitionOpenSinceMonth,
                "CompetitionOpenSinceYear":data.CompetitionOpenSinceYear,
                "Promo2":data.Promo2,
                "Promo2SinceWeek":data.Promo2SinceWeek,
                "Promo2SinceYear":data.Promo2SinceYear,
                "isPromoMonth":data.isPromoMonth}
    
    try:
        prediction=predict(user_input)
        
        return JSONResponse(status_code=200,content={"sales_prediction":f"{round(prediction,2)}"})
    except Exception as e:
        
        return JSONResponse(status_code=500,content={"message":str(e)})
        