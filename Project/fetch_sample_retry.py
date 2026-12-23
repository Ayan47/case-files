import requests
import json
from pathlib import Path

HERE = Path(__file__).parent        # the Project folder
OUT = HERE / "Output"               # every result lands here
OUT.mkdir(exist_ok=True)

url1 = "https://boards-api.greenhouse.io/v1/boards/stripe/jobs"
url2 = "https://api.lever.co/v0/postings/palantir?mode=json"

r1 = requests.get(url=url1)
file1 = OUT / "greenhouse.json"
with open (file1,'w') as f:
    json.dump(r1.json(), f, indent=2)


r2 = requests.get(url=url2)
file2 = OUT / "lever.json"
with open (file2, 'w') as f:
    json.dump(r2.json(), f, indent=2)