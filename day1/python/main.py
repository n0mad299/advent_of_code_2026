import sys
import heapq
from collections import defaultdict
from math import prod

def part1(items):
    return prod(v for _, v in heapq.nlargest(3, items))

def part2(items):
    return prod(v for _, v in heapq.nsmallest(3, items))

# input from stdin
if __name__ == '__main__':
    counter = defaultdict(int)
    for line in sys.stdin.readlines():
        counter[int(line.strip())] += 1
    items = list((v, u) for u, v in counter.items())
    print(part1(items))
    print(part2(items))


