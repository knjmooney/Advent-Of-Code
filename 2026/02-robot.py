import json
from requests_cache import CachedSession

data = (
    CachedSession()
    .get(
        "https://adventofcode.com/2026/day/2/input",
        cookies=json.load(open("cookie.json")),
    )
    .content.strip()
    .decode()
)

mapping = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
data = sorted(data, key=mapping.get, reverse=True)

distance = 0
for d in data:
    distance += ((mapping[d] - distance) % 6) or 6
print(distance)