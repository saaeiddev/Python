import requests
url = "https://www.wto.org/english/tratop_e/agric_e/agric_e.htm"
data = requests.get(url)
print(data.text)