import requests

API_KEY = "your_api_key_here"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data["cod"] == 200:
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        print(f"City: {city}")
        print(f"Temperature: {temp}°C")
        print(f"Weather: {weather}")
        print(f"Humidity: {humidity}%")
    else:
        print("City not found!")

# Example
city = input("Enter city name: ")
get_weather(city)

