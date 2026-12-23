import json
from pathlib import Path

import requests

HERE = Path(__file__).parent        # the Project folder
OUT = HERE / "Output"               # every result lands here
OUT.mkdir(exist_ok=True)

response = requests.get(url="https://api.lever.co/v0/postings/palantir?mode=json")
# filename = OUT / "greenhouse_sample.json"
filename = OUT / "lever_sample.json"
data = response.json()
with open(filename, "w") as f:
    json.dump(data, f, indent=2)
# print(data['jobs'][0].keys())
print(data[0].keys())