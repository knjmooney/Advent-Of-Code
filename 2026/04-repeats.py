import json
from requests_cache import CachedSession
from itertools import combinations

data = (
    CachedSession()
    .get(
        "https://adventofcode.com/2026/day/4/input",
        cookies=json.load(open("cookie.json")),
    )
    .content.strip()
    .decode()
)

def can_merge(row, wl):
    for t in range(1, len(row)):
        ub = len(row) - wl * t
        for s in range(ub):
            ns = s + wl * t
            c0 = row[s] != '?'
            c1 = row[ns] != '?'
            c2 = row[ns] != row[s]
            if c0 and c1 and c2:
                return False
    return True

def score(row):
    for wl in range(1, len(row)):
        if can_merge(row, wl):
            return wl
    return len(row)

data = data.splitlines()
print(sum(score(d) for d in data))
print(score(''.join(data)))