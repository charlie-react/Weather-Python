import requests
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()

def get_current_weather(city="Ibadan"):
   
    request_url =f"https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_KEY")}&q={city}&units=metric"
    
    weather = requests.get(request_url).json()
    return weather
    # pprint(weather)
    
    # print(f"\nCurrent weather for {weather["name"]} is {weather["main"]["temp"]} and feels like a {weather["weather"][0]["description"]}.\n")
if __name__ =="__main__":   
     print("\nWelcome to The Weather\n")
     city = input("\nPlease enter your city..\n") 
     if not bool(city.strip()):
        city="Kansas City"
        weather= get_current_weather(city)  
        print("\n")
        pprint(weather)  