
def part1(data):
    with open(data, "r", encoding="utf-8") as f:
        counter = 0
        position = 50
        for linea in f:
            linea = linea.rstrip("\n")
            (addr, value) = (linea[0], int(linea[1:]))
            value = -value if addr == "L" else value
            position = (position - value) % 100
            print(f"line {linea} position: {position}")
            counter += int(position == 0)
        print(f"Password: {counter}")

def part2(data):
    with open(data, "r", encoding="utf-8") as f:
        counter = 0
        position = 50
        for linea in f:
            linea = linea.rstrip("\n")
            (addr, value) = (linea[0], int(linea[1:]))
            value = -value if addr == "L" else value
            target_pos = position + value
            min_value = min(position, target_pos)
            max_value = max(position, target_pos)
            if position == 0: counter -= 1
            #Como contar palos del 30 al 52:  52 - (30 - 1) = 52 - 29 = 23. Esta vez modulo 100
            counter += (max_value // 100) - ((min_value - 1) // 100)
            position = target_pos % 100
            print(f"line {linea} position: {position} counter: {counter}")
        print(f"Password: {counter}")

if __name__ == "__main__":

    file = "input2.txt"
    part1(file)
    part2(file)
