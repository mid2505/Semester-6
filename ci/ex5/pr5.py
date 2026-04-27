import random
import sys

SIZE = 0
world = []
agent_pos = [0, 0]
has_gold = False
wumpus_alive = True
bump_flag = False
scream_flag = False

def get_valid_coords(prompt):
    """Ensures user inputs are within grid and not on starting position."""
    while True:
        try:
            inp = input(prompt).split()
            if len(inp) != 2:
                print("Please enter two numbers (e.g., '1 2').")
                continue
            x, y = map(int, inp)
            if 0 <= x < SIZE and 0 <= y < SIZE:
                if [x, y] == [0, 0]:
                    print("Cannot place hazards at 0 0.")
                    continue
                return x, y
            print(f"Coordinates must be 0 to {SIZE-1}.")
        except ValueError:
            print("Invalid input. Use integers.")

def create_world(size):
    global world
    world = [["" for _ in range(size)] for _ in range(size)]
    
    print("\nEnvironment Setup")
    # Place Wumpus
    wx, wy = get_valid_coords("Enter Wumpus coordinates (row col): ")
    world[wx][wy] = "W"
    
    # Place Gold
    while True:
        gx, gy = get_valid_coords("Enter Gold coordinates (row col): ")
        if world[gx][gy] == "":
            world[gx][gy] = "G"
            break
        print("Occupied. Choose another spot.")

    # Place Pits
    try:
        num_input = input("How many Pits to place? ")
        num_pits = int(num_input)
    except ValueError:
        num_pits = 0
        
    for i in range(num_pits):
        while True:
            px, py = get_valid_coords(f"Enter coordinates for Pit {i+1}: ")
            if world[px][py] == "":
                world[px][py] = "P"
                break
            print("Occupied. Choose another spot.")

def init_display():
    print("\nInitial Map")
    for i in range(SIZE):
        for j in range(SIZE):
            if [i,j] == agent_pos: print("A", end=" ")
            elif world[i][j] == "": print(".", end=" ")
            else: print(world[i][j], end=" ")
        print()
    print("A:Agent | W:Wumpus | P:Pit | G:Gold")

def display():
    print("\nCurrent Location")
    for i in range(SIZE):
        for j in range(SIZE):
            if [i,j] == agent_pos:
                print("A", end=" ")
            else:
                print(".", end=" ")
        print()

def sensor():
    global bump_flag, scream_flag
    x, y = agent_pos
    stench = False
    breeze = False
    
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "W" and wumpus_alive: stench = True
            if world[nx][ny] == "P": breeze = True

    glitter = (world[x][y] == "G")

    sensor_list = [
        "Stench" if stench else "none",
        "Breeze" if breeze else "none",
        "Glitter" if glitter else "none",
        "Bump" if bump_flag else "none",
        "Scream" if scream_flag else "none"
    ]
    print("Sensors:", sensor_list)
    bump_flag = False
    scream_flag = False

def move(dx, dy):
    global agent_pos, bump_flag
    nx, ny = agent_pos[0] + dx, agent_pos[1] + dy
    if 0 <= nx < SIZE and 0 <= ny < SIZE:
        agent_pos = [nx, ny]
        check()
    else:
        bump_flag = True
        print("Bumped into a wall")
    display()
    sensor()

def check():
    x, y = agent_pos
    if world[x][y] == "P":
        print("Fell in Pit. Game Over.")
        sys.exit()
    if world[x][y] == "W" and wumpus_alive:
        print("Killed by Wumpus. Game Over.")
        sys.exit()
    if world[x][y] == "G":
        print("Glitter detected")

def grab():
    global has_gold
    x, y = agent_pos
    if world[x][y] == "G":
        has_gold = True
        world[x][y] = ""
        print("Gold Grabbed. Reach the exit.")
    else:
        print("Nothing here to grab")
    display()
    sensor()

def shoot():
    global wumpus_alive, scream_flag
    print("Arrow fired")
    killed = False
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = agent_pos[0]+dx, agent_pos[1]+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "W":
                print("Wumpus Dead")
                world[nx][ny] = ""
                wumpus_alive = False
                killed = True
                break
    if killed:
        scream_flag = True
    else:
        print("Missed")
    display()
    sensor()

def main():
    global SIZE
    print("Wumpus World System")
    try:
        size_input = input("Enter grid size: ")
        SIZE = int(size_input)
        create_world(SIZE)
        init_display()
        display()
        sensor()
        while True:
            print("\nActions: W:up S:down A:left D:right G:grab F:shoot E:exit")
            cmd = input("Action: ").upper()
            if cmd == "W": move(-1,0)
            elif cmd == "S": move(1,0)
            elif cmd == "A": move(0,-1)
            elif cmd == "D": move(0,1)
            elif cmd == "G": grab()
            elif cmd == "F": shoot()
            elif cmd == "E":
                if has_gold:
                    print("Status: Win")
                else:
                    print("Status: Exited")
                break
    except (EOFError, KeyboardInterrupt):
        sys.exit()

if __name__ == "__main__":
    main()

