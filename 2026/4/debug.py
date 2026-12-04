import json

with open("2026/4/with_stripping.json", "r") as f:
    with_strip = json.load(f)

with open("2026/4/without_stripping.json", "r") as f:
    without_strip = json.load(f)

for key, val in with_strip.items():
    if without_strip[key] != val:
        print(key, val, without_strip[key])