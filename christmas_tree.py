import time
import random
import os

# python3 christmas_tree.py로 실행

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
    print('\033[2J\033[H', end='')

def create_tree():
    tree = [
        "        *        ",
        "       ***       ",
        "      *****      ",
        "     *******     ",
        "    *********    ",
        "   ***********   ",
        "  *************  ",
        " *************** ",
        "*****************",
        "       |||       ",
        "       |||       "
    ]
    return tree

def create_snow_layer(width, density):
    snow = ""
    for _ in range(width):
        if random.random() < density:
            snow += random.choice(['*', '•', '·'])
        else:
            snow += " "
    return snow

def decorate_tree(tree, ornaments):
    decorated = []
    for i, line in enumerate(tree):
        if i < len(tree) - 2:
            new_line = ""
            for char in line:
                if char == '*' and random.random() < 0.15:
                    new_line += random.choice(ornaments)
                else:
                    new_line += char
            decorated.append(new_line)
        else:
            decorated.append(line)
    return decorated

def animate_snow():
    tree = create_tree()
    ornaments = ['o', 'O', '@', '+']
    width = 20

    snow_layers = []
    max_layers = 5

    frame = 0

    try:
        while True:
            clear_screen()

            if frame % 2 == 0:
                snow_layers.insert(0, create_snow_layer(width, 0.3))
                if len(snow_layers) > max_layers:
                    snow_layers.pop()

            for snow in snow_layers:
                print(snow)

            print()

            decorated_tree = decorate_tree(tree, ornaments)

            for line in decorated_tree:
                print(line)

            print("\n  🎄 메리 크리스마스! 🎄")
            print("  🎅 Merry Christmas! 🎅")

            time.sleep(0.5)
            frame += 1

    except KeyboardInterrupt:
        clear_screen()
        print("\n🎄 즐거운 크리스마스 되세요! 🎄\n")

if __name__ == "__main__":
    animate_snow()