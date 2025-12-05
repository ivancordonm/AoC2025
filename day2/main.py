import math

def part1(data):
    f = open(data, "r")
    line = f.readline().strip()
    ranges = line.split(",")
    total = 0
    for r in ranges:
        (start, end) = r.split("-")
        for i in range(int(start), int(end) + 1):
            if is_invalid_id_1(i):
                print(f"id invalid: {i}")
                total += i
    print(f"total invalid ids: {total}")


def part2(data):
    f = open(data, "r")
    line = f.readline().strip()
    ranges = line.split(",")
    total = 0
    for r in ranges:
        (start, end) = r.split("-")
        for i in range(int(start), int(end) + 1):
            if is_invalid_id_2(i):
                print(f"invalid id: {i}")
                total += i
    print(f"total invalid ids: {total}")


def is_invalid_id_1(id, n=2):
    if n == 1:
        return str(id) == str(id)[0] * len(str(id))
    id_str = str(id)
    length = len(id_str) // n
    blocks = [id_str[i : i + length] for i in range(0, len(id_str), length)]
    return len(set(blocks)) == 1


def is_invalid_id_2(id):
    if len(str(id)) == 1:
        return False
    divisors = list(get_divisors_sqrt(len(str(id))))
    for d in divisors:
        if is_invalid_id_1(id, d):
            return True
    return False


def get_divisors_sqrt(n):
    large_divisors = []
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                large_divisors.append(n // i)
    for divisor in reversed(large_divisors):
        yield divisor


if __name__ == "__main__":
    file = "input2.txt"
    part1(file)
    part2(file)
