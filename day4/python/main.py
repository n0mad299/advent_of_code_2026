import sys
from itertools import batched
from functools import reduce

def is_valid(barcode: str, candidate: int) -> bool:
    def reducer(acc: list[set], substr: str) -> list[set]:
        for st, curr in zip(acc, substr):
            if curr != '?':
                st.add(curr)
        return acc
    
    def check(acc: list[set]) -> bool:
        return all(len(st) <= 1 for st in acc)
    
    return check(reduce(reducer, batched(barcode, candidate), [set() for _ in range(candidate)]))

def is_valid_opt(barcode: str, candidate: int) -> bool:
    acc = [set() for _ in range(candidate)]
    for s in batched(barcode, candidate):
        for st, curr in zip(acc, s):
            if curr != '?':
                st.add(curr)
                if len(st) > 1:
                    return False

    return True


def minimum_instructions(barcode: str) -> int:
    n = len(barcode)
    for i in range(1, n):
        if is_valid_opt(barcode, i):
            return i
    return n

def part1(codes: list[str]) -> int:
    return sum(minimum_instructions(barcode) for barcode in codes)

def part2(codes: list[str]) -> int:
    return minimum_instructions(''.join(codes))


if __name__ == '__main__':
    codes = [line.strip() for line in sys.stdin.readlines()]
    print(part1(codes))
    print(part2(codes))

