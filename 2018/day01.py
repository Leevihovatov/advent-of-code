def main():
    with open("input01.txt", "r") as f:
        data = f.read().splitlines()

    changes = [int(x) for x in data]
    silver = sum(changes)

    freq = 0
    freqs = [0]
    n = len(changes)
    i = 0

    # slow
    while True:
        if i >= n:
            i = 0

        freq += changes[i]

        if freq in freqs:
            gold = freq
            break
        else:
            freqs.append(freq)
            i += 1
        

    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()