import requests

def get_weather():
    # Replace the text inside the quotes with your actual API Key from OpenWeatherMap
    api_key = "9615746bdea75216ff6cba8ca312cd00"
    city = input("Enter city name: ")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            print(f"\nCity: {city}")
            print(f"Temperature: {temp}°C")
            print(f"Condition: {desc}")
        else:
            print("\nError: City not found. Check your API key or City name.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    get_weather()