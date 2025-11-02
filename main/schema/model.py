import pickle
import pandas as pd
from pathlib import Path
from main.schema.user_input import user_input

BASE_DIR = Path(__file__).resolve().parent 

MODEL_DIR = BASE_DIR.parent.parent / "Model"

model_path = MODEL_DIR / "model.pkl"
scalar_path = MODEL_DIR / "scalar.pkl"
ohe_path= MODEL_DIR / "ohe.pkl"
le_path= MODEL_DIR / "le.pkl"


with open(ohe_path,"rb") as f:
    ohe=pickle.load(f)
    
with open(le_path,"rb") as f:
    le=pickle.load(f)
    
with open(model_path,"rb") as f:
    model=pickle.load(f)
    
with open(scalar_path,"rb") as f:
    scalar=pickle.load(f)

expected_features = scalar.feature_names_in_

    

def to_dataframe(user_input:dict):
    df=pd.DataFrame([user_input])
    
    df["Date"]=pd.to_datetime(df["Date"])
    
    df["Day"]=pd.DatetimeIndex(df["Date"]).weekday
    df["Year"]=pd.DatetimeIndex(df["Date"]).year
    df["Month"]=pd.DatetimeIndex(df["Date"]).month
    df["Weekend"]=df["Day"].isin([5,6]).astype("int")
        
    df["Assortment"]=le.transform(df["Assortment"])
    df["Competetion_Year-Difference"]=abs(df["Year"]-df["CompetitionOpenSinceYear"])
    df["PromoYear-difference"]=abs(df["Year"]-df["Promo2SinceYear"])
        
    encoded = ohe.transform(df[["StateHoliday", "StoreType"]])
    ohe_cols = ohe.get_feature_names_out(["StateHoliday", "StoreType"])
    encoded_df = pd.DataFrame(encoded, columns=ohe_cols, index=df.index)
        
    df=df.set_index("Date")
    df = df.drop(["StateHoliday", "StoreType","CompetitionOpenSinceYear","Promo2SinceYear"],axis=1)
    df = pd.concat([df, encoded_df], axis=1)
     
    for col in ['lag1', 'lag7', 'rolling7_mean']:
            if col not in df.columns:
                df[col]=0
                
    df=df[expected_features]
            
    return df
        

def predict(user_input:dict):
    
    df=to_dataframe(user_input)
    
    scalar_df=scalar.transform(df)
    prediction=model.predict(scalar_df)
    
    return float(prediction[0])


