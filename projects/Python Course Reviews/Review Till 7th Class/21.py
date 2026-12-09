import requests

url = "https://www.digikala.com/product/dkp-799702"
data = requests.get(url)
data_text = data.text
print(data_text.find("قیمت"))


