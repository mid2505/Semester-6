import random
import sys

SIZE = 0
world = []
agent_pos = [0, 0]
has_gold = False
wumpus_alive = True
bump_flag = False
scream_flag = False

def create_world(size):
    global world
    world = [["" for _ in range(size)] for _ in range(size)]
    num_pits = round((size*size)*0.2)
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

def init_display():
    print("World:")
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
    print("A:Agent\nW:Wumpus\nP:Pit\nG:Gold")

def display():
    print("\nCurrent Grid:")
    for i in range(SIZE):
        for j in range(SIZE):
            if [i,j] == agent_pos:
                print("A", end=" ")
            else:
                print(".", end=" ")
        print()
    print("A = Agent")
def sensor():
    global bump_flag, scream_flag
    x,y = agent_pos
    strench = False
    if wumpus_alive:
        for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx = x+dx
            ny = y+dy
            if 0 <= nx < SIZE and 0 <= ny < SIZE:
                if world[nx][ny] == "W":
                    strench = True
                    break

    breeze = False
    for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx = x+dx
        ny = y+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "P":
                breeze = True
                break

    
    glitter = (world[x][y] == "G")

    sensor_list = [
        "Strench" if strench else "none",
        "Breeze" if breeze else "none",
        "Glitter" if glitter else "none",
        "Bump" if bump_flag else "none",
        "Scream" if scream_flag else "none"
    ]

    print("\nSensors:", sensor_list)

    bump_flag = False
    scream_flag = False

def move(dx, dy):
    global agent_pos, bump_flag
    x = agent_pos[0] + dx
    y = agent_pos[1] + dy
    if x < 0 or x >= SIZE or y < 0 or y >= SIZE:
        bump_flag = True
        print("Bump Wall")
        display()
        sensor()
        return
    agent_pos = [x,y]
    check()
    display()
    sensor()

def check():
    global has_gold
    x,y = agent_pos
    if world[x][y] == "P":
        display()
        print("Fell in Pit Game Over")
        sys.exit()
    if world[x][y] == "W" and wumpus_alive:
        display()
        print("Wumpus killed you Game Over")
        sys.exit()
    if world[x][y] == "G":
        print("Gold Found")

def grab():
    global has_gold
    x,y = agent_pos
    if world[x][y] == "G":
        has_gold = True
        world[x][y] = ""
        print("Gold Grabbed. Game Cleared")
        sys.exit()
    else:
        print("No Gold")

    display()
    sensor()

def shoot():
    global wumpus_alive, scream_flag
    print("Arrow fired")
    killed = False
    for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx = agent_pos[0]+dx
        ny = agent_pos[1]+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "W":
                print("WUMPUS DEAD")
                world[nx][ny] = ""
                wumpus_alive = False
                killed = True
                break
    if killed:
        scream_flag = True
        display()
        sensor()
    else:
        print("Missed")
        display()
        sensor()


def main():
    global SIZE
    print("WUMPUS WORLD")
    try:
        SIZE = int(input("Enter grid size: "))
    except ValueError:
        print("Invalid size")
        return
    create_world(SIZE)
    init_display()
    display()
    sensor()
    while True:
        print("\nControls: [W->up, S->down, A->left, D->right, G->grab, F->shoot E->exit]")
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

if __name__ == "__main__":
    main()
