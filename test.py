import requests

url = "http://127.0.0.1:5000/submit_score"
data = {"player": "Colin", "score": 4200}

response = requests.post(url, json=data)
print(response.json())