import requests
url = "https://www.python.org/"
data = requests.get(url)
print(data.text)