import requests

city = input("Enter a city name: ")
print("Fetching weather for: " + city)

# Connect to the weather API
url = f"https://wttr.in/{city}?format=j1"
response = requests.get(url)

# Convert the internet data into a Python format
weather_data = response.json()

# Pull out the current temperature
current_condition = weather_data['current_condition'][0]
temp_c = current_condition['temp_C']

# Convert Celsius string to a number and calculate Fahrenheit
temp_f = (float(temp_c) * 9/5) + 32

print(f"The current temperature in {city} is {temp_c}°C / {temp_f}°F")