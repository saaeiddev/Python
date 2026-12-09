import requests

url = "https://www.digikala.com/product/dkp-799702"
data = requests.get(url)
print(data.text)
print(data.ok)
for i in range(799702, 799709):
    url = f"https://www.digikala.com/product/dkp-{i}"
    data = requests.get(url)
    print(data)