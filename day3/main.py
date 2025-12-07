def part1(data):
    with open(data, "r") as f:
        total = 0
        for line in f:
            line = line.rstrip("\n")
            total += get_two_max(line)
    print(f"total: {total}")


def part2(data):
    with open(data, "r") as f:
        total = 0
        for line in f:
            line = line.rstrip("\n")
            total += get_n_max(line, 12)
    print(f"total: {total}")


def get_two_max(jolts):
    list_of_jolts = [c for c in jolts]
    max_jolt = 0
    mleft = "0"
    for i in range(len(jolts) - 1):
        if list_of_jolts[i] <= mleft:
            continue
        mleft = list_of_jolts[i]
        for c in list_of_jolts[i + 1:]:
            if int(list_of_jolts[i] + c) > max_jolt:
                max_jolt = int(list_of_jolts[i] + c)
    return max_jolt


def get_n_max(jolts, n):
    list_of_jolts = [c for c in jolts]
    window = list_of_jolts[len(list_of_jolts) - n:]
    for i in range(len(jolts) - n - 1, -1, -1):
        if list_of_jolts[i] >= window[0]:
            max_value = 0
            window.insert(0, list_of_jolts[i])
            index = 0
            for j in range(1, len(window)):
                window_copy = window[:]
                window_copy.pop(j)
                if int("".join(window_copy)) > max_value:
                    index = j
                    max_value = int("".join(window_copy))
            window.pop(index)
    return int("".join(window))


if __name__ == "__main__":
    file = "input2.txt"
    part1(file)
    part2(file)
