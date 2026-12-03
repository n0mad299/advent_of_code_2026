from collections import Counter

PATTERN = "roygbv"

def distance(program):
    current_index = 0
    ans = 0
    for ch in program:
        next_index = PATTERN.find(ch)
        ans += next_index - current_index
        if current_index >= next_index:
            ans += len(PATTERN)
        current_index = next_index
    return ans

def rearrange(program):
    counter = Counter(program)
    pairs = list(sorted(counter.items(), key=lambda tup: (PATTERN[1:] + PATTERN[0]).find(tup[0]), reverse=True))
    if not pairs:
        return 0

    ans = 0
    current_index = PATTERN.find(pairs[0][0])
    for letter, count in pairs:
        ans += (count - 1) * len(PATTERN)

        next_index = PATTERN.find(letter)
        ans += next_index - current_index
        if current_index >= next_index:
            ans += len(PATTERN)
        current_index = next_index

    return ans


if __name__ == '__main__':
    program = input()
    print(distance(program))
    print(rearrange(program))



