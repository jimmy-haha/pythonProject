import requests

api_key_weather = '196b9bc464e4b3878d1e74ebfa8caf49'


# https://openweathermap.org/current
def get_temperature(city_name, unit):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key_weather}&units={unit}'
    
    response = requests.get(url)
    json_data = response.json()
    return json_data['main']


city_name = input("PLEASE INPUT THE CITY NAME: \n")
temperature_unit = 'F' if input("CHOOSE TEMPERATURE UNIT(F for Fahrenheit or C for Celsius) \n").lower() == 'f' else 'C'

if temperature_unit == 'F':
    main = get_temperature(city_name, 'Imperial')
else:
    main = get_temperature(city_name, 'metric')
print(
    f"The current temperature in {city_name} is {main['temp']}{'°F' if temperature_unit == 'F' else '°C'}")
