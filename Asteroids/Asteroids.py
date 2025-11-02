import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

def get_cord_of_asteroids(map_data):
    """
    Trouve les coordonnées de tous les astéroïdes (tout ce qui n'est pas '.')
    sur une carte donnée.
    """
    cords = []
    
    for i in range(h):
        for j in range(h):
            if map_data[i][j] != ".":
                # map_data[i] est une chaîne, map_data[i][j] est un caractère
                cords.append({'name': map_data[i][j], 'x': i, 'y': j})
    
    # Tri descendant basé sur la valeur du caractère (comme 'Z' avant 'A')
    cords.sort(key=lambda item: ord(item['name']), reverse=True)
    return cords


w, h, t1, t2, t3 = [int(i) for i in input().split()]
first_map = []
second_map = []

for i in range(h):
    first_picture_row, second_picture_row = input().split()
    first_map.append(first_picture_row)  # first_map est une liste de chaînes
    second_map.append(second_picture_row)

asteroids_cord_map_1 = get_cord_of_asteroids(first_map)
asteroids_cord_map_2 = get_cord_of_asteroids(second_map)
print(asteroids_cord_map_1, file=sys.stderr)
print(asteroids_cord_map_2, file=sys.stderr)

third_map = [["." for _ in range(h)] for _ in range(h)]

if t2 - t1 != 0:
        # Calcule le ratio de temps une seule fois
        time_ratio = (t3 - t2) / (t2 - t1)
        
        for i in range(len(asteroids_cord_map_1)):
            # Calcule la nouvelle position (extrapolation linéaire)
            # x_t3 = x_t2 + (vitesse) * (temps_écoulé)
            # vitesse = (x_t2 - x_t1) / (T2 - T1)
            # temps_écoulé = (T3 - T2)
            
            _x = math.floor(asteroids_cord_map_2[i]['x'] + (asteroids_cord_map_2[i]['x'] - asteroids_cord_map_1[i]['x']) * time_ratio)
            _y = math.floor(asteroids_cord_map_2[i]['y'] + (asteroids_cord_map_2[i]['y'] - asteroids_cord_map_1[i]['y']) * time_ratio)

            if (0 <= _x < h) and (0 <= _y < h):
                print(f"x: {_x} y: {_y}", file=sys.stderr)
                third_map[_x][_y] = asteroids_cord_map_2[i]['name']

for row in third_map:
        # row est une liste de caractères, ex: ['.', 'A', '.']
        # "".join(row) la convertit en chaîne, ex: ".A."
    print("".join(row))



