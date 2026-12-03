

def readPos():
    with open("input.txt", "r") as file:
        positions = []
        for line in file:
            positions.append(line)

        return positions

def checkCol(positions, col_num):
    top = []
    total = 0
    for i in range(len(positions[col_num])):
        if positions[col_num][i] == '#':
            top.append(i)

    if len(top) > 1:
        for i in range(len(top)-1):
            for j in range(i+1, len(top)):
                k = col_num + top[j] - top[i]
                if k < len(positions) and positions[k][top[i]] == '#' and positions[k][top[j]] == '#':
                    total += 1

    return total

def findCorners(positions):
    corners = []
    for i in range(len(positions)):
        for j in range(len(positions[i])):
            if positions[i][j] == '#':
                corners.append((i, j))
    return corners

def subtract(i, j, corners):
    (x, y) = corners[i]
    (a, b) = corners[j]
    return(b - y, x - a)

def checkSide(i, j, corners):
    result = subtract(i, j, corners)
    cor1 = (corners[i][0] + result[0], corners[i][1] + result[1])
    cor2 = (corners[j][0] + result[0], corners[j][1] + result[1])

    if cor1 in corners and cor2 in corners:
        return True

total = 0
positions = readPos()
corners = findCorners(positions)

for i in range(len(corners) - 1):
    for j in range(i+1, len(corners)):
        if checkSide(i, j, corners):
            total += 1

print(f"{total=}")