import requests
import json
response = requests.get(url="https://api.lever.co/v0/postings/palantir?mode=json")
# filename = "greenhouse_sample.json"
filename = "lever_sample.json"
data = response.json()
with open(filename,'w') as f:
    json.dump(data,f, indent=2)
# print(data['jobs'][0].keys())
print(data[0].keys())