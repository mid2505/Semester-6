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
    while True:
        try:
            inp = input(prompt).split()
            if len(inp) != 2:
                print("Enter two numbers (e.g., '1 2').")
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
    
    print("\n--- Environment Setup ---")
    # 1. Place Wumpus
    wx, wy = get_valid_coords("Enter Wumpus coordinates (row col): ")
    world[wx][wy] = "W"
    
    # 2. Place Gold
    while True:
        gx, gy = get_valid_coords("Enter Gold coordinates (row col): ")
        if world[gx][gy] == "":
            world[gx][gy] = "G"
            break
        print("Occupied. Choose another spot.")

    # 3. Pit Placement Options
    print("\nPit Placement Options:")
    print("1. Enter total count (randomly placed)")
    print("2. Enter specific coordinates")
    choice = input("Select option (1 or 2): ")

    if choice == "1":
        try:
            count = int(input("How many pits to generate? "))
            placed = 0
            while placed < count:
                px, py = random.randint(0, SIZE-1), random.randint(0, SIZE-1)
                if world[px][py] == "" and [px, py] != [0, 0]:
                    world[px][py] = "P"
                    placed += 1
        except ValueError:
            print("Invalid count. No pits placed.")
    else:
        try:
            num_pits = int(input("How many pits to manually place? "))
            for i in range(num_pits):
                while True:
                    px, py = get_valid_coords(f"Enter coordinates for Pit {i+1}: ")
                    if world[px][py] == "":
                        world[px][py] = "P"
                        break
                    print("Occupied. Choose another spot.")
        except ValueError:
            print("Invalid input.")

def sensor():
    global bump_flag, scream_flag
    x, y = agent_pos
    strench = False
    breeeez = False
    
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if world[nx][ny] == "W" and wumpus_alive: strench = True
            if world[nx][ny] == "P": breeeez = True

    # Percept logic: 'Shoot' becomes 'Scream' if a Wumpus was killed
    sensor_list = [
        "Strench" if strench else "none",
        "Breeeez" if breeeez else "none",
        "Glitter" if world[x][y] == "G" else "none",
        "Bump" if bump_flag else "none",
        "Scream" if scream_flag else "none"
    ]
    print("Percepts:", sensor_list)
    bump_flag = False
    scream_flag = False

def shoot():
    global wumpus_alive, scream_flag
    print("Action: Shooting arrow...")
    hit = False
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = agent_pos[0]+dx, agent_pos[1]+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE and world[nx][ny] == "W":
            world[nx][ny] = ""
            wumpus_alive = False
            scream_flag = True # This triggers the 'Scream' percept in the next sensor check
            hit = True
            print("Target hit.")
            break
    if not hit:
        print("Arrow missed.")
    display()
    sensor()

def move(dx, dy):
    global agent_pos, bump_flag
    nx, ny = agent_pos[0] + dx, agent_pos[1] + dy
    if 0 <= nx < SIZE and 0 <= ny < SIZE:
        agent_pos = [nx, ny]
        x, y = agent_pos
        if world[x][y] == "P":
            print("Fell in Pit. Game Over.")
            sys.exit()
        if world[x][y] == "W" and wumpus_alive:
            print("Killed by Wumpus. Game Over.")
            sys.exit()
    else:
        bump_flag = True
    display()
    sensor()

def display():
    print(f"\nLocation: {agent_pos}")

def main():
    global SIZE
    try:
        SIZE = int(input("Enter grid size: "))
        create_world(SIZE)
        display()
        sensor()
        while True:
            cmd = input("\nW,A,S,D:Move | G:Grab | F:Shoot | E:Exit: ").upper()
            if cmd == "W": move(-1,0)
            elif cmd == "S": move(1,0)
            elif cmd == "A": move(0,-1)
            elif cmd == "D": move(0,1)
            elif cmd == "G":
                if world[agent_pos[0]][agent_pos[1]] == "G":
                    global has_gold
                    has_gold = True
                    world[agent_pos[0]][agent_pos[1]] = ""
                    print("Gold collected.")
                else: print("Nothing here.")
            elif cmd == "F": shoot()
            elif cmd == "E": break
    except (EOFError, KeyboardInterrupt): sys.exit()

if __name__ == "__main__":
    main()

