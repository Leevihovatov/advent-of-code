def main():
    with open("input02.txt", "r") as f:
        data = f.read().splitlines()
    program = data[0]
    program.split()

    silver = 0
    gold = 0

    waypoints = {
        "r": {"order":1, "count":0},
        "o": {"order":2, "count":0},
        "y": {"order":3, "count":0},
        "g": {"order":4, "count":0},
        "b": {"order":5, "count":0},
        "v": {"order":6, "count":0}
    }


    current_wp = "r"

    for wp in program:
        if current_wp == wp:
            silver += 6
        elif waypoints[wp]["order"] > waypoints[current_wp]["order"]:
            silver += waypoints[wp]["order"] - waypoints[current_wp]["order"]
        elif waypoints[wp]["order"] < waypoints[current_wp]["order"]:
            silver += 6 - waypoints[current_wp]["order"] + waypoints[wp]["order"]

        waypoints[wp]["count"] += 1
        current_wp = wp

    current_wp = "r"
    potential = ["r", 0]

    while True:
        for wp, d in waypoints.items():
            if d["count"] > 0:
                if current_wp == wp and 6 > potential[1]:
                    potential = [wp, 6]
                elif waypoints[wp]["order"] > waypoints[current_wp]["order"] and waypoints[wp]["order"] - waypoints[current_wp]["order"] > potential[1]:
                    potential = [wp, waypoints[wp]["order"] - waypoints[current_wp]["order"]] 
                elif waypoints[wp]["order"] < waypoints[current_wp]["order"] and 6 - waypoints[current_wp]["order"] + waypoints[wp]["order"] > potential[1]:
                    potential = [wp, 6 - waypoints[current_wp]["order"] + waypoints[wp]["order"]]

        if potential[1] == 0:
            break


        if current_wp == potential[0]:
            gold += 6 * waypoints[potential[0]]["count"]
        elif waypoints[potential[0]]["order"] > waypoints[current_wp]["order"]:
            gold += (waypoints[potential[0]]["order"] - waypoints[current_wp]["order"]) + 6 * (waypoints[potential[0]]["count"] - 1)
        elif waypoints[potential[0]]["order"] < waypoints[current_wp]["order"]:
            gold += (6 - waypoints[current_wp]["order"] + waypoints[potential[0]]["order"]) + 6 * (waypoints[potential[0]]["count"] - 1)

        waypoints[potential[0]]["count"] = 0
        current_wp = potential[0]
        potential[1] = 0

    print(f'Silver: {silver}')
    print(f'Gold: {gold}')

if __name__ == "__main__":
    main()