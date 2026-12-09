import requests
url = "https://www.wikipedia.org"
data = requests.get(url)
data_j = data.json()
print(data)