import requests
url = "http://www.tsetmc.com"
data = requests.get(url)
print(data.text)

