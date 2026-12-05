from typing import Callable
from collections import deque

# assumes command is valid
def parse(command : str) -> Callable[int, int]:
    def read_int(start):
        i = start
        num = 0
        while i < len(command) and command[i].isdigit():
            num = num * 10 + int(command[i])
            i += 1
        return num, i

    if command[1] == '/':
        return lambda x: x // read_int(2)[0]
    elif command[1] == '*':
        return lambda x: x * read_int(2)[0]
    elif command.startswith('[bksp'):
        return lambda x: x // 10
    elif command.startswith('[oct'):
        return lambda x: int(oct(x)[2:])

    num, idx = read_int(1)
    if idx < len(command) and command[idx] == ']':
        return lambda x: x * 10 + num
    
    def replace(num, a, b):
        return int(str(num).replace(str(a), str(b)))

    return lambda x: replace(x, num, read_int(idx + 2)[0])

def backtrack(cnt, current_state, available_commands, values=set()):
    if cnt >= 3:
        x = 0
        for f in current_state:
            x = f(x)
        values.add(x)
        return

    for f in available_commands:
        current_state.append(f)
        backtrack(cnt + 1, current_state, available_commands, values)
        current_state.pop()

def part1(available_commands: list[Callable[int, int]]) -> int:
    values = set()
    backtrack(0, [], available_commands, values)
    return sum(values)

def part2(available_commands: list[Callable[int, int]]) -> int:
    q = deque([0])
    values = set([0])
    while q:
        v = q.popleft()
        for cmd in available_commands:
            res = cmd(v)
            if res not in values and res < 10000:
                q.append(res)
                values.add(res)
    return sum(values)

if __name__ == '__main__':
    available_commands = list(map(parse, input().split()))
    print(part1(available_commands))
    print(part2(available_commands))
