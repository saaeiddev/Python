import requests
# url = "https://malekpourmie.com"
# data = requests.get(url)
# print(data.text)

Token = "8fb3142b589b277713e3955ffb213233"
url = f"api.openweathermap.org/data/2.5/weather?lat=35&lon=51&appid={Token}"
data = requests.get(url)
data_j = data.json()
print(data_j)
