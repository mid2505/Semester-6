import random

SIZE = 0
world = []
agent_pos = [0, 0]
has_gold = False
wumpus_alive = True

# -------- CREATE WORLD --------
def create_world(size):
    global world
    world = [["" for _ in range(size)] for _ in range(size)]
    num_pits = max(1, size // 2)
    # pits
    for _ in range(num_pits):
        while True:
            x = random.randint(0, size-1)
            y = random.randint(0, size-1)
            if world[x][y] == "" and [x,y] != agent_pos:
                world[x][y] = "P"
                break
    # wumpus
    while True:
        x = random.randint(0, size-1)
        y = random.randint(0, size-1)
        if world[x][y] == "" and [x,y] != agent_pos:
            world[x][y] = "W"
            break
    # gold
    while True:
        x = random.randint(0, size-1)
        y = random.randint(0, size-1)
        if world[x][y] == "" and [x,y] != agent_pos:
            world[x][y] = "G"
            break

# -------- DISPLAY --------
def init_display():
    print("World")
    for i in range(SIZE):
        for j in range(SIZE):
            if [i,j] == agent_pos:
                print("A", end=" ")
            elif world[i][j] == "W":
                print("W", end=" ")
            elif world[i][j] == "P":
                print("P", end=" ")
            elif world[i][j] == "G":
                print("G", end=" ")
            else:
                print(".", end=" ")
        print()
    print("A = Agent\tW = Wumpus\tP = Pit\tG = Gold")

def display():
    print("\nCURRENT GRID")
    for i in range(SIZE):
        for j in range(SIZE):
            if [i,j] == agent_pos:
                print("A", end=" ")
            else:
                print(".", end=" ")
        print()
    print("A = Agent")

# -------- SENSOR --------

def sensor():
    x,y = agent_pos
    print("\nSENSORS:")
    if world[x][y] == "G":
        print("Glitter")
    breeze = False
    smell = False
    for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx = x+dx
        ny = y+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "P":
                breeze = True
            if world[nx][ny] == "W":
                smell = True
    if breeze:
        print("Breeze")
    if smell:
        print("Smell")
    if not breeze and not smell:
        print("Safe")

# -------- MOVE --------

def move(dx, dy):
    global agent_pos
    x = agent_pos[0] + dx
    y = agent_pos[1] + dy
    if x < 0 or x >= SIZE or y < 0 or y >= SIZE:
        print("BUMP WALL")
        display()
        return
    agent_pos = [x,y]
    check()
    display()
    sensor()

# -------- CHECK --------

def check():
    global has_gold
    x,y = agent_pos
    if world[x][y] == "P":
        display()
        print("Fell in PIT GAME OVER")
        exit()
    if world[x][y] == "W" and wumpus_alive:
        display()
        print("WUMPUS killed you GAME OVER")
        exit()
    if world[x][y] == "G":
        print("GOLD FOUND")


# -------- GRAB --------

def grab():
    global has_gold
    x,y = agent_pos
    if world[x][y] == "G":
        has_gold = True
        world[x][y] = ""
        print("GOLD GRABBED.Game Cleared")
        exit()
    else:
        print("No gold")

    display()
    sensor()

# -------- SHOOT --------

def shoot():
    global wumpus_alive
    print("Arrow fired")
    for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx = agent_pos[0]+dx
        ny = agent_pos[1]+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "W":
                print("WUMPUS DEAD")
                world[nx][ny] = ""
                wumpus_alive = False
                display()
                return
    print("Missed")
    display()


# -------- MAIN --------

def main():
    global SIZE
    print("WUMPUS WORLD")
    SIZE = int(input("Enter grid size: "))
    create_world(SIZE)
    init_display()
    display()
    sensor()
    while True:
        print("\nControls: W S A D G F E")
        key = input("Move: ").upper()
        if key == "W":
            move(-1,0)
        elif key == "S":
            move(1,0)
        elif key == "A":
            move(0,-1)
        elif key == "D":
            move(0,1)
        elif key == "G":
            grab()
        elif key == "F":
            shoot()
        elif key == "E":
            if has_gold:
                print("YOU WON")
            else:
                print("EXITED")
            break
        else:
            print("Invalid")

main()
