import requests
url = "https://faradars.org/how-to-learn/machine-learning-and-data-mining"
data = requests.get(url)
data_text = data.text
print(data_text)
