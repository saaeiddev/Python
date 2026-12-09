import requests
url = "https://mft.info/lesson/5c486339c0f9473c0c006798/Network+"
data = requests.get(url)
print(data.text)