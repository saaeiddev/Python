import requests
url = "https://www.tgju.org/profile/price_dollar_rl/technical"
data = requests.get(url)
print(data.text)