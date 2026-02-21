import requests
from datetime import datetime

def get_weather():
    api_key = "9615746bdea75216ff6cba8ca312cd00"
    city = input("Enter city name: ")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            
            # Get current time from your computer
            now = datetime.now()
            current_time = now.strftime("%H:%M:%S")
            current_date = now.strftime("%d-%m-%Y")
            
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind = data['wind']['speed']
            
            print(f"\n--- Weather in {city.capitalize()} ---")
            print(f"Date: {current_date} | Time: {current_time}")
            print(f"Temperature: {temp}°C")
            print(f"Humidity: {humidity}%")
            print(f"Wind Speed: {wind} m/s")
            print(f"Condition: {desc.capitalize()}")
        else:
            print("\nError: City not found. Check your API key or City name.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    get_weather()