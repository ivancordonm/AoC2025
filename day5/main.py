def part1(data):
    ids, freshness = load_data(data)
    total = 0
    for ingredient in ids:
        for r in freshness:
            if ingredient in range(r[0], r[1] + 1):
                total += 1
                break
    print("Total fresh ingredients:", total)

def load_data(data):
    is_id = False
    ids = []
    freshness = []
    with open(data, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line == "":
                is_id = True
                continue
            if is_id:
                ids.append(int(line))
            else:
                freshness.append([int(p)  for p in line.split('-')])
        return ids, freshness


def part2(data):
    ids, freshness = load_data(data)
    freshness.sort()
    i = 0
    while i < len(freshness) - 1:
        if (freshness[i+1][0] <= freshness[i][1] ) or (freshness[i][1] >= freshness[i+1][1]):
            freshness[i][0] = min(freshness[i][0], freshness[i+1][0])
            freshness[i][1] = max(freshness[i][1], freshness[i+1][1])
            freshness.pop(i+1)
        else:
            i += 1
    total = 0
    for r in freshness:
        total += r[1] - r[0] + 1
    print("Total fresh ingredients after merging ranges:", total)


if __name__ == "__main__":
    file = "input2.txt"
    # part1(file)
    part2(file)
