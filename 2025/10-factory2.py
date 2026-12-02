"""
I've tried a couple of different things, but I keep going memeory bound
 - A-star
  - Every button press goes on the queue
  - The heuristic is the largest difference between matching elements of
    current score and target score.
 - Dynamic programming
  - Start with target, then deduct button from target
  - Keep asking what is the minimum for updated target
  - Cache the result
  - I tried different tactics for choosing the next button
   - This speeds it up a little
   - 
"""

from collections import deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from itertools import combinations, combinations_with_replacement
import json
import math
from requests_cache import CachedSession
import numpy

data = (
    CachedSession()
    .get(
        "https://adventofcode.com/2025/day/10/input",
        cookies=json.load(open("cookie.json")),
    )
    .content.decode()
)

# data = '''[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
# [...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
# [.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}'''

def diff(x, y):
    return tuple(a - b for a, b in zip(x, y))

def target_to_set(target):
    target = target[1:-1]
    bits = {k for k, v in enumerate(target) if v == "#"}
    result = 0
    for p in bits:
        result |= 1 << p
    return result

def buttons_to_list(buttons, width):
    buttons = [set(int(e) for e in b[1:-1].split(',')) for b in buttons]
    buttons = tuple(tuple(1 if e in set(b) else 0 for e in range(width)) for b in buttons)
    return tuple(reversed(sorted(buttons, key=lambda x: len(x))))

def joltage_to_list(joltage):
    return tuple(int(j) for j in joltage[1:-1].split(','))

@cache
def backtrack(joltage, i, buttons):
    if any(j < 0 for j in joltage):
        return None
    if all(j == 0 for j in joltage):
        return i
    for j in range(len(buttons)):
        result = backtrack(diff(joltage, buttons[j]), i + 1, buttons[j:])
        if result:
            return result
    return None

data = [(d[0], d[1:-1], d[-1]) for d in (e.split() for e in data.splitlines())]

result = 0
for target, buttons, joltage in data:
    # target = target_to_set(target)
    joltage = joltage_to_list(joltage)
    buttons = buttons_to_list(buttons, len(joltage))
    result = backtrack(joltage, 0, buttons)
    print(result)