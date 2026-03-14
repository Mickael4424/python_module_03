import math
from typing import Optional, Tuple


def parsing_coordinates(coord_str: str) -> Optional[Tuple[int, int, int]]:
    try:
        parts = coord_str.replace(" ", "").split(",")
        if len(parts) != 3:
            raise ValueError(f"Expected 3 coordinates, "
                             f"received only {len(parts)}")
        x3 = int(parts[0])
        y3 = int(parts[1])
        z3 = int(parts[2])
        print(f'Parsing coordinates: \"{coord_str}\"')
        tuple3 = (x3, y3, z3)
        print(f'Parsed position: {tuple3}')
    except ValueError as e:
        print(f'Parsing invalid coordinates: "{coord_str}"')
        print(f'Error parsing coordinates: {e}')
        print(f'Error details - Type: {type(e).__name__}, Args: ("{e}",)')
        return None
    return tuple3


def main():

    print("=== Game Coordinate System ===\n")

    # position created
    tuple_1: Tuple[int, int, int] = (0, 0, 0)
    tuple_2: Tuple[int, int, int] = (10, 20, 5)
    print(f"Position created: {tuple_2}")
    x1, y1, z1 = tuple_1
    x2, y2, z2 = tuple_2
    distance: float = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
    print(f"Distance between {tuple_1} and {tuple_2}: {distance:.2f}")
    print()

    # parsing new coordinates
    coord_str: str = "3, 4, 0"
    tuple_2 = parsing_coordinates(coord_str)
    x2, y2, z2 = tuple_2
    distance: float = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
    print(f"Distance between {tuple_1} and {tuple_2}: {distance:.1f}")
    print()

    # parsing new coordinates
    coord_str: str = "abc,def,ghi"
    tuple_3 = parsing_coordinates(coord_str)
    if tuple_3 is None:
        print()
    else:
        tuple_3 = parsing_coordinates(coord_str)
        x3, y3, z3 = tuple_3
        distance: float = math.sqrt((x3 - x1)**2 + (y3 - y1)**2 + (z3 - z1)**2)
        print(f"Distance between {tuple_1} and {tuple_3}: {distance:.1f}")

    # unpacking demonstation
    print("Unpacking demonstration:")
    x2, y2, z2 = tuple_2
    print(f"Player at x={x2}, y={y2}, z={z2}")
    print(f"Coordinates: X={x2}, Y={y2}, Z={z2}")


if __name__ == "__main__":
    main()
