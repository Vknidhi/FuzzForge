import requests

url = "http://127.0.0.1:5000/register"

data = {"age": 19}

response = requests.post(url, json=data, timeout=5)

print("Status Code:", response.status_code)
print("Response:", response.text)