def main():
    with open("input02.txt", "r") as f:
        data = f.read().splitlines()

    twice = 0
    thrice = 0

    ord_list = []

    for id in data:
        counts = 128 * [0]
        ords = [[],id]

        for char in id:
            counts[ord(char)] += 1
            ords[0].append(ord(char))
        ord_list.append(ords)

        if 2 in counts:
            twice += 1
        if 3 in counts:
            thrice += 1

    silver = twice * thrice
    gold = ''

    i = 0
    for i in range(len(ord_list)-1):
        for j in range(i+1, len(ord_list)):
            diffs = [x for x in [a - b for a, b in zip(ord_list[i][0], ord_list[j][0])] if x != 0]
            if len(diffs) == 1:
                for k in range(len(ord_list[i][1])):
                    if ord_list[i][1][k] == ord_list[j][1][k]:
                        gold += ord_list[i][1][k]

    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()