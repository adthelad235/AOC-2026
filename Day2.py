global colours

colours = { 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 0 }

def distance(current: chr, next: chr):
    diff = colours[next] - colours[current]

    if colours[current] >= colours[next]:
        return len(colours) + diff

    return diff

def part1(line: str):
    total = 0
    current = 'r'

    for c in line:
        total += distance(current, c)
        current = c

    print(total)

def part2():
    count =  { 'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0 }

    with open("input.txt", "r") as f:
        for c in f.readline():
            count[c] += 1

    line = ""

    for col in reversed(colours):
        line += col * count[col]

    part1(line)

part2()
