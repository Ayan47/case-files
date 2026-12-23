import requests
import json
with open('/Users/ag47/Desktop/case_files/Project/companies.json','r') as f:
    config = json.load(f)
companies = config["companies"]
for company in companies:
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    r = requests.get(url)
    data = r.json()
    print(company, len(data["jobs"]))
    with open(f"{company}.json", "w") as f:
        json.dump(data, f, indent=2)