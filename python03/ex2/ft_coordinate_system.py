import math


def get_player_pos():
    while True:
        pos_tup = ()

        pos = input("Enter new coordinates as floats in format 'x,y,z': ")

        if "," not in pos:
            print("Invalid syntax")
            continue

        pos_str_list = pos.split(",")

        if len(pos_str_list) != 3:
            print("Invalid number of coordinates")
            continue

        for coordinate in pos_str_list:
            try:
                pos_tup += (float(coordinate),)
            except ValueError as e:
                print(f"Error on parameter '{coordinate}': {e}")
                break

        if len(pos_tup) == 3:
            return pos_tup


def main():
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    first_pos = get_player_pos()

    print(f"Got a first tuple: {first_pos}")
    print(f"It includes: X={first_pos[0]}, Y={first_pos[1]}, Z={first_pos[2]}")

    distance_to_centre = math.sqrt(
        first_pos[0]**2 +
        first_pos[1]**2 +
        first_pos[2]**2
    )

    print(f"Distance to center: {distance_to_centre:.4f}")

    print()

    print("Get a second set of coordinates")
    second_pos = get_player_pos()

    print(f"Got a second tuple: {second_pos}")
    print(f"It includes: X={second_pos[0]}, Y={second_pos[1]}, Z={second_pos[2]}")

    distance_between = math.sqrt(
        (first_pos[0] - second_pos[0])**2 +
        (first_pos[1] - second_pos[1])**2 +
        (first_pos[2] - second_pos[2])**2
    )

    print(f"Distance between the 2 sets of coordinates: {distance_between:.4f}")


if __name__ == "__main__":
    main()
