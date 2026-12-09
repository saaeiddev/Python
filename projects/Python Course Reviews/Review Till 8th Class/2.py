import requests
url = "https://web.whatsapp.com/"
data = requests.get(url)
print(data.text)

url_2 = "https://faradars.org/how-to-learn/robotics"
data_2 = requests.get(url_2)
print(data_2.text)