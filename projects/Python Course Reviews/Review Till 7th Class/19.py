name = "saeid"
name2 = name[1:]
name3 = name[2:]
print(name2.find("d"))
print(name3.find("i"))


import requests

url = "https://motamem.org/"
data = requests.get(url)
print(data.text)

