def main():
    with open("input03.txt", "r") as f:
        data = f.read().splitlines()

    fabric = []
    n = 1000
    for i in range(n):
        fabric.append(n*[0])


    for d in data:
        x = int(d.split()[2].replace(':','').split(',')[0])
        y = int(d.split()[2].replace(':','').split(',')[1])
        w = int(d.split()[3].split('x')[0])
        h = int(d.split()[3].split('x')[1])

        for i in range(y, y+h):
            for j in range(x, x+w):
                fabric[i][j] += 1

    flat_fabric = [c for c in [x for xs in fabric for x in xs] if c > 1]

    for d in data:
        id = d.split()[0].replace('#','')
        x = int(d.split()[2].replace(':','').split(',')[0])
        y = int(d.split()[2].replace(':','').split(',')[1])
        w = int(d.split()[3].split('x')[0])
        h = int(d.split()[3].split('x')[1])

        overlap = False
        for i in range(y, y+h):
            for j in range(x, x+w):
                if fabric[i][j] > 1:
                    overlap = True
                    break
            if overlap:
                break

        if not overlap:
            gold = id
            break
    
    silver = len(flat_fabric)

    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()