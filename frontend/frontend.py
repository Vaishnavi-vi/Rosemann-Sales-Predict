import streamlit as st
import requests
from PIL import Image

API_URL="http://127.0.0.1:8000/predict"

st.set_page_config("Predict Sales",layout="centered")
page=st.sidebar.radio("Go to",["Intro","Predict Sales"])
if page=="Intro":
    st.title("Predict Sales")
    image=Image.open("C:\\Users\\Dell\\Downloads\Sales_forecasting.png")
    st.image(image,use_container_width=True)
elif page=="Predict Sales":
    st.title("Predict Sales")

    st.header("Enter your details here")
    
    date = st.date_input("Date")
    store = st.number_input("Store", min_value=0, max_value=1115, step=1)
    open_store = st.selectbox(" You have to enter 1 here-Open", [1, 0])
    promo = st.selectbox("Promo", [0, 1])
    store_type = st.selectbox("Store Type", ["a","b","c","d"])
    state_holiday = st.selectbox("State Holiday", ["0","a","b","c"])
    school_holiday = st.selectbox("School Holiday", [0,1])
    assortment = st.selectbox("Assortment", ["a","b","c"])
    competition_distance = st.number_input("Competition Distance", min_value=1999, max_value=7585, step=100)
    competition_month = st.number_input("Competition Open Since Month", min_value=0, max_value=99, step=1)
    competition_year = st.number_input("Competition Open Since Year", min_value=1899, max_value=2100, step=1)
    promo2 = st.selectbox("Promo2", [0,1])
    promo2_week = st.number_input("Promo2 Since Week", min_value=0, max_value=52, step=1)
    promo2_year = st.number_input("Promo2 Since Year", min_value=1899, max_value=2100, step=1)
    is_promo_month = st.selectbox("Is Promo Month", [0,1])
    
    if st.button("Predict Sales"):
        input_data = {
        "Date": str(date),
        "Store": store,
        "Open": open_store,
        "Promo": promo,
        "StoreType": store_type,
        "StateHoliday": state_holiday,
        "SchoolHoliday": school_holiday,
        "Assortment": assortment,
        "CompetitionDistance": competition_distance,
        "CompetitionOpenSinceMonth": competition_month,
        "CompetitionOpenSinceYear": competition_year,
        "Promo2": promo2,
        "Promo2SinceWeek": promo2_week,
        "Promo2SinceYear": promo2_year,
        "isPromoMonth": is_promo_month
    }
       
        st.json(input_data)
        

        try:
            response=requests.post(API_URL,json=input_data)
            if response.status_code in [201,202,200]:
                result=response.json()
                st.success(f"Sales Prediction:{result['sales_prediction']}")
            else:
                st.warning(f"API Error: {response.status_code} -> {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to fastapi")