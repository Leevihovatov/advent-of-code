def main():
    with open("input03.txt", "r") as f:
        data = f.read().splitlines()

    silver = 0
    gold = 0

    side = 0

    def is_valid_square(corners):
        for coords in corners:
            if coords[0] < 0 or coords[1] < 0:
                return False
            try:
                if data[coords[0]][coords[1]] == '.':
                    return False
            except IndexError:
                return False
        return True
    
    side = [0, 0]
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == '#':
                for j in range(y, len(data)):
                    for i in range(x + 1, len(data[0])):
                        if data[j][i] == '#':
                            side = [j - y, i - x]
                            corners = [
                                (y, x),
                                (j, i),
                                (j + side[1], i - side[0]),
                                (y + side[1], x - side[0])
                            ]

                            if is_valid_square(corners):
                                if y == j:
                                    silver += 1
                                gold += 1

    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()