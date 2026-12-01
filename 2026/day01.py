def main():
    with open("input01.txt", "r") as f:
        data = f.read().splitlines()
    
    silver = 1
    gold = 1

    ids = {}

    for d in data:
        if int(d) not in ids:
            ids[int(d)] = 1
        else:
            ids[int(d)] += 1

    sorted_ids = sorted(ids.items(), key=lambda item: item[1])

    for i in range(3):
        silver *= sorted_ids[-(i+1)][0]
        gold *= sorted_ids[i][0]
    
    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()