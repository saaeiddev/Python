import requests

url = "https://www.geeksforgeeks.org/"
data = requests.get(url)
print(data.text)