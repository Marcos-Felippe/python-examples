import requests

# link do open_weather: https://openweathermap.org/

API_KEY = ""
lat = -22.828078
lon = -47.177840
link = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&lang=pt_br"

request = requests.get(link)
request_dic = request.json()
description = request_dic['weather'][0]['description']
temp = request_dic['main']['temp'] - 273.15
city = request_dic['name']
country = request_dic['sys']['country']

print(request_dic)
print(f'A temperatura em {city}/{country} é de: {temp:.2f}°C, {description}')
