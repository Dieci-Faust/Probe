import json
with open("config.json","r",encoding="utf-8") as f:
    settings = json.load(f)
print(settings)