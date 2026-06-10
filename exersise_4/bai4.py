import json
sv = {"ten": "duy","diem": 8.5}

s = json.dumps(sv,ensure_ascii=False)

data = json.loads(s)
print(data["ten"]) 
