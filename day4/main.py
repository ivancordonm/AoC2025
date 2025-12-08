def part1(data):
    with open(data, "r", encoding="utf-8") as f:
        grid = []
        for line in f:
            count = 0
            grid.append([c for c in line.rstrip("\n")])
        for i in range(len(grid[0])):
            for j in range(len(grid)):
                if grid[j][i] == '@' and count_rolls_around(grid, i, j) < 4:
                    count += 1
    print("Numer of rolls fewer than 4 around:", count)

def count_rolls_around(grid, i, j):
    total = 0
    if i - 1 >= 0 and j - 1 >= 0:
        total += int(grid[j - 1][i - 1]== '@')
    if j - 1 >= 0:
        total += int(grid[j - 1][i]== '@')
    if i + 1 < len(grid[0]) and j - 1 >= 0:
        total += int(grid[j - 1][i + 1]== '@')
    if i - 1 >= 0:
        total += int(grid[j][i - 1]== '@')
    if i + 1 < len(grid[0]):
        total += int(grid[j][i + 1]== '@')
    if i - 1 >= 0 and j + 1 < len(grid):
        total += int(grid[j + 1][i - 1]== '@')
    if j + 1 < len(grid):
        total += int(grid[j + 1][i]== '@')
    if i + 1 < len(grid[0]) and j + 1 < len(grid):
        total += int(grid[j + 1][i + 1]== '@')
    return total


def part2(data):
    with open(data, "r", encoding="utf-8") as f:
        grid = []
        total = 0
        for line in f:
            grid.append([c for c in line.rstrip("\n")])
            # print("Initial grid:")
            # print(grid)
        while True:
            partial = 0
            for i in range(len(grid[0])):
                for j in range(len(grid)):
                    if grid[j][i] == '@' and count_rolls_around(grid, i, j) < 4:
                        grid[j][i] = '.'
                        partial += 1
            # print(grid)
            total += partial
            if partial == 0:
                break
        print("Total rolls removed:", total)

if __name__ == "__main__":
    file = "input2.txt"
    part1(file)
    part2(file)
