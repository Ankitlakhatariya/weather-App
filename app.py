import streamlit as st
import requests 
from dotenv import load_dotenv
load_dotenv()
import os 
st.set_page_config(page_title="the weather page",page_icon="🌞")
st.title("wether app 🌦️")
st.write("Enter the city name and click the button to get information")
city=st.text_input("Enter the name of the city").strip()

API_KEY=os.getenv('Weather_API_KEY')

APP_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button("fetch weatherdata")==True):
    res=requests.get(APP_URL)
    if(res.status_code==200):
        st.success("wether is fetch succesfully  💦💦💦💦💦💦💦 ")
        
    
    data=res.json()
    
    #fetch the weather information in variable 
    temperature=data["main"]["temp"]
    humadity=data["main"]["humidity"]
    windspeed=data["wind"]["speed"]
    weather=data['weather'][0]['main']
    name=data['name']
    country=data['sys']['country']
    
    st.subheader(f'weather for {name},{country}')
    
    
    col1,col2=st.columns(2)
    col3,col4=st.columns(2)

    col1.metric('Temperature',f'🌡️{temperature}°C')
    col2.metric("Humadity",f'💦{humadity}%')
    col3.metric('wind speed',f'🍃{windspeed}m/s')
    col4.metric('Weather',f'🌥️{weather}')
    st.metric('city',f'🏙️{city}')
    
    # which folder has maximum size ans=>in that virtual env is more size 
   