count = {}

with open("input.txt", "r") as f:
    for line in f:
        count[int(line)] = count.get(int(line), 0) + 1

count_s = iter({k: count[k] for k in sorted(count, key=count.get)})

print(next(count_s) * next(count_s) * next(count_s))