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

def gt(x, y):
    return any(a > b for a, b in zip(x, y))

def add(x, y):
    return tuple(a + b for a, b in zip(x, y))

def add_bits(x, y):
    x = x[:]
    for i in range(len(x)):
        x[i] += y & 1
        y >>= 1
    return x

def diff(x, y):
    return tuple(a - b for a, b in zip(x, y))

def divide(x, y):
    return tuple(a // y for a in x)

def heuristic(curr, target):
    return max(b - a for a, b in zip(curr, target))

def find_target_p1(target, buttons):
    results = []
    width = max(b.bit_length() for b in buttons)
    for i in range(1, 1 + len(buttons)):
        combos = list(combinations_with_replacement(buttons, i))
        for combo in combos:
            reduced = 0
            score = [0] * width
            for button in combo:
                reduced ^= button
                score = add_bits(score, button)
            if reduced == target:
                results.append((i, score))
    return results

def find_target(target, buttons):
    todo = [(1 + heuristic(b, target), 1, i, b) for i, b in enumerate(buttons)]
    heapify(todo)
    visited = dict()
    while todo:
        _, presses, i, scores = heappop(todo)
        if scores in visited:
            continue
        visited[scores] = presses
        left = diff(target, scores)
        if left in visited:
            print('result2', visited[left] + presses, new, target, flush=True)
            return visited[left] + presses
        for j, b in enumerate(buttons):
            non_zero_joltages = [a != b for a, b in zip(target, scores)]
            if b[non_zero_joltages.index(True)] != 1:
                continue

            new = add(scores, b)
            if new == target:
                print('result', presses, new, target, flush=True)
                return 1 + presses
            if gt(new, target):
                continue
            heappush(todo, ((1 + presses + heuristic(new, target), presses + 1, j, new)))

data = [(d[0], d[1:-1], d[-1]) for d in (e.split() for e in data.splitlines())]

@cache
def dp(joltage):
    if all(j == 0 for j in joltage):
        # print('Good:', joltage)
        return 0
    if any(j < 0 for j in joltage):
        # print('Bad:', joltage)
        return None
    gcd = math.gcd(*joltage)
    if gcd > 1:
        this = dp(divide(joltage, gcd))
        if this:
            return gcd * this
    results = []
    for button in buttons:
        non_zero_joltages = [j for j in joltage if j != 0]
        min_non_zero = min(non_zero_joltages)
        if button[joltage.index(min_non_zero)] != 1:
            continue
        # print('Try:', joltage, button, diff(joltage, button))
        result = dp(diff(joltage, button))
        if result != None:
            # return 1 + result
            # print('Found')
            results.append(result)
    return 1 + min(results) if results else None

result = 0
for target, buttons, joltage in data:
    target = target_to_set(target)
    joltage = joltage_to_list(joltage)
    buttons = buttons_to_list(buttons, len(joltage))
    # result += dp(joltage)
    # print(result, joltage, flush=True)
    # print(dp.cache_info(), flush=True)
    # dp.cache_clear()

    # print('target', target)
    # print('buttons', buttons)
    # print('joltage', joltage)
    # results = find_target_p1(target, buttons)
    # print(len(results))

    result += find_target(joltage, buttons)
    print(result, joltage, flush=True)


print(result)