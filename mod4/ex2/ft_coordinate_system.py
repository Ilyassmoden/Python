import math
import sys


def chek_stoke(Tuple: tuple) -> bool:
    for i in Tuple:
        try:
            float(i)
        except ValueError:
            return False
    return True


def chek_arg() -> str:
    print("Invalide syntax")
    coordin: str = input("Entre new coordinates "
                         "floats in format")
    while len(sys.argv) < 1:
        print("Invalide syntax")
        coordin: str = input("Entre new coordinates "
                             "floats in format")
    return coordin


def stoke_Tuple(coord: str) -> tuple:
    Tuple: tuple = ()
    i = 0
    while i < len(coord):
        if coord[i] == ',':
            Tuple += (coord[:i],)
            next = coord[i + 1:]
            coord = next
            i = 0
        i += 1

    Tuple += (next,)
    return Tuple

def get_player_pos() -> None:
    print("=== Game Coordinate System ===")
    for i in ["first"]:
        print(f"Get a {i} set of coordinates")
        coord: str = input("Entre new coordinates "
                           "floats in format: ")

        if len(sys.argv) < 1:  # chek size argement
            coord = chek_arg()

        Tuple: tuple = stoke_Tuple(coord)
        print(Tuple)
        while chek_stoke(Tuple) is False or len(Tuple) != 3:
            coord = chek_arg()
            Tuple: tuple = stoke_Tuple(coord)
        else:
            Tupl_f: tuple = ()
            for i in Tuple:
                Tupl_f += (float(i),)
        print("Got a first tuple: ", Tupl_f)
        x = Tupl_f[0]
        y = Tupl_f[1]
        z = Tupl_f[2]
        print(f"It includesL X={Tupl_f[0]}, Y={Tupl_f[1]}, Z={Tupl_f[2]}")
        dis1 = math.sqrt((y**2)+(x**2)+(z**2))
        print(f"Distance to center: {dis1}")

    for i in ["Second"]:
        print(f"Get a {i} set of coordinates")
        coord: str = input("Entre new coordinates "
                           "floats in format: ")

        if len(sys.argv) < 1:  # chek size argement
            coord = chek_arg()

        Tuple: tuple = stoke_Tuple(coord)
        print(Tuple)
        while chek_stoke(Tuple) is False or len(Tuple) != 3:
            coord = chek_arg()
            Tuple: tuple = stoke_Tuple(coord)
        else:
            Tupl_f: tuple = ()
            for i in Tuple:
                Tupl_f += (float(i),)
        print("Got a first tuple: ", Tupl_f)
        x2 = Tupl_f[0]
        y2 = Tupl_f[1]
        z2 = Tupl_f[2]
        print(f"It includesL X={Tupl_f[0]}, Y={Tupl_f[1]}, Z={Tupl_f[2]}")
        dis2 = math.sqrt(((x-x2)**2)+((y-y2)**2)+((z-z2)**2))

    print(f"Distance between the 2 sets of coordinates:{dis2}")


get_player_pos()
