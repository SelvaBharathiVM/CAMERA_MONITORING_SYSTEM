import requests
import json

try:
    response = requests.get('http://127.0.0.1:5000/camera-status')
    print("Status Code:", response.status_code)
    print("Response Data:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print("Error:", str(e))