import sys
from collections import defaultdict, deque
from collections.abc import Mapping

def parse(line: str) -> (int, list[int]):
    def read_int(start: int) -> (int, int):
        num = 0
        while start < len(line) and line[start].isdigit():
            num = num * 10 + int(line[start])
            start += 1
        return num, start

    u, idx = read_int(0)
    neighbors = []
    i = idx + 1
    while i < len(line):
        num, i = read_int(i)
        neighbors.append(num)
        i += 1
    return u, neighbors

def find_corners(graph: Mapping[int, list[int]]) -> list[int]:
    return [u for u, v in graph.items() if len(v) == 2]

def minimum_distance_in_graph(src: list[int], graph: Mapping[int, list[int]]) -> collections.defaultdict[int, float]:
    minimum_distance = defaultdict(lambda: float('inf'))
    q = deque([])
    for c in src:
        q.append(c)
        minimum_distance[c] = 0
    while q:
        node = q.popleft()
        for neighbor in graph[node]:
            if minimum_distance[neighbor] > minimum_distance[node] + 1:
                q.append(neighbor)
                minimum_distance[neighbor] = minimum_distance[node] + 1
    return minimum_distance

def nodes_at_distance(src: tuple[int, int], distance: int) -> set[tuple[int, int]]:
    q = deque([src])
    visited = set([src])
    d = 0
    res = set()
    while q:
        for _ in range(len(q)):
            x, y = q.popleft()
            if d == distance:
                res.add((x, y))
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nx < 0 or ny < 0 or (nx, ny) in visited:
                    continue
                q.append((nx, ny))
                visited.add((nx, ny))
        if d == distance:
            return res
        d += 1
    return set()

def is_valid_for_given_corner(graph: Mapping[int, list[int]], target_coordinate: tuple[int, int], fixed_coordinates: list[tuple[int, int]], corner: int, target: int) -> bool:
    mindist = minimum_distance_in_graph([corner], graph)
    for sx, sy in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
        valid = True
        for fci, fc in enumerate(fixed_coordinates, 1):
            valid = valid and (mindist[target] - mindist[fci] == sx * (target_coordinate[0] - fc[0]) + sy * (target_coordinate[1] - fc[1]))
        if valid:
            return True
    return False

def part1(graph: Mapping[int, list[int]]) -> int:
    corners = find_corners(graph)
    min_dist = minimum_distance_in_graph(corners, graph)
    max_distance_from_corner = 0
    center = -1
    for u, v in min_dist.items():
        max_distance_from_corner = max(max_distance_from_corner, v)
        if v == max_distance_from_corner:
            center = u
    return center

def part2(graph: Mapping[int, list[int]], FIXED_COORDS, TARGET) -> (int, int):
    distances_to_target = [minimum_distance_in_graph([i + 1], graph)[TARGET] for i in range(len(FIXED_COORDS))]
    candidates = [nodes_at_distance(src, dist) for src, dist in zip(FIXED_COORDS, distances_to_target)]
    st = set.intersection(*candidates)
    corners = find_corners(graph)
    for target_coordinate in st:
        valid = True
        for corner in corners:
            valid = valid and is_valid_for_given_corner(graph, target_coordinate, FIXED_COORDS, corner, TARGET)
        if valid:
            return target_coordinate
    raise ValueError('invalid state')

if __name__ == '__main__':
    graph = defaultdict(list)
    degree = defaultdict(int)
    for u, neighbors in map(parse, sys.stdin.readlines()):
        for v in neighbors:
            graph[u].append(v)
            graph[v].append(u)

    FIXED_COORDS = [(47, 30), (29, 59), (56, 35)]
    TARGET = 2026

    print(part1(graph))
                
    print(part2(graph, FIXED_COORDS, TARGET))
