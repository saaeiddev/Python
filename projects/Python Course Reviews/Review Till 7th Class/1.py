import requests
url = "https://faranesh.com/blog/learning-bourse-trade-step-by-step"
data = requests.get(url)
print(data.text)