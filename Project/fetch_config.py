import json
from pathlib import Path

import requests

HERE = Path(__file__).parent        # the Project folder
OUT = HERE / "Output"               # every result lands here
OUT.mkdir(exist_ok=True)

with open(HERE / "companies.json", "r") as f:
    config = json.load(f)
companies = config["companies"]

for company in companies:
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    r = requests.get(url)
    data = r.json()
    print(company, len(data["jobs"]))
    with open(OUT / f"{company}.json", "w") as f:
        json.dump(data, f, indent=2)