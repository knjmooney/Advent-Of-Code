import json
from requests_cache import CachedSession
from itertools import combinations

data = (
    CachedSession()
    .get(
        "https://adventofcode.com/2026/day/3/input",
        cookies=json.load(open("cookie.json")),
    )
    .content.strip()
    .decode()
)

def tadd(a, b):
    return (a[0] + b[0], a[1] + b[1])

def tdiff(a, b):
    return (a[0] - b[0], a[1] - b[1])

def rr(a):
    return (-a[1], a[0])

trees = {(i, j) for i, d in enumerate(data.splitlines()) for j, e in enumerate(d) if e == '#'}

print(trees)
count = 0
for e in combinations(trees, 2):
    a, b = sorted(e)
    diff = tdiff(a, b)
    n1 = tadd(a, rr(diff))
    n2 = tadd(b, rr(diff))
    if n1 in trees and n2 in trees:
        count+=1

print(count//2)