import sys

def part1(grid):
    m, n = len(grid), len(grid[0])
    ans = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell != '#':
                continue
            for k in range(1, min(n - j, m - i)):
                ans += int(grid[i + k][j] == '#' and grid[i][j + k] == '#' and grid[i + k][j + k] == '#')
    return ans

def part2(grid):
    m, n = len(grid), len(grid[0])
    ans = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            for k in range(1, min(n - j, m - i)):
                for rot in range(k):
                    ans += int(grid[i][j + rot] == '#' and grid[i + k - rot][j] == '#' and grid[i + rot][j + k] == '#' and grid[i + k][j + k - rot] == '#')
    return ans


if __name__ == '__main__':
    grid = [line.strip() for line in sys.stdin.readlines()]
    print(part1(grid))
    print(part2(grid))

