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
    """Ensures input is within grid and not in the 0,0 / 0,1 / 1,0 safety zone."""
    while True:
        try:
            inp = input(prompt).split()
            if len(inp) != 2:
                print("Enter two numbers (e.g., '1 2').")
                continue
            x, y = map(int, inp)
            if 0 <= x < SIZE and 0 <= y < SIZE:
                # Safety check for start and neighbors
                if (x, y) in [(0, 0), (0, 1), (1, 0)]:
                    print("Cannot place hazards at (0,0) or its neighbors (0,1), (1,0).")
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

    # 3. Pit Placement Logic
    print("\nPit Options: 1. Random by Count | 2. Manual Coordinates")
    choice = input("Select (1 or 2): ")

    if choice == "1":
        try:
            count = int(input("How many pits to generate randomly? "))
            placed = 0
            while placed < count:
                px, py = random.randint(0, SIZE-1), random.randint(0, SIZE-1)
                # Ensure no pits in safety zone or on existing items
                if world[px][py] == "" and (px, py) not in [(0,0), (0,1), (1,0)]:
                    world[px][py] = "P"
                    placed += 1
        except ValueError:
            print("Invalid count.")
    else:
        try:
            num = int(input("How many pits to place manually? "))
            for i in range(num):
                while True:
                    px, py = get_valid_coords(f"Enter coordinates for Pit {i+1}: ")
                    if world[px][py] == "":
                        world[px][py] = "P"
                        break
                    print("Occupied. Choose another spot.")
        except ValueError:
            print("Invalid input.")

def print_environment():
    print("\nInitial Environment Map:")
    for i in range(SIZE):
        for j in range(SIZE):
            if [i, j] == agent_pos:
                print("A", end=" ")
            elif world[i][j] == "":
                print("-", end=" ")
            else:
                print(world[i][j], end=" ")
        print()
    print("Legend: A=Agent, W=Wumpus, P=Pit, G=Gold, -=Empty")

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

    sensor_list = [
        "Strench" if strench else "none",
        "Breeeez" if breeeez else "none",
        "Glitter" if world[x][y] == "G" else "none",
        "Bump" if bump_flag else "none",
        "Scream" if scream_flag else "none"
    ]
    print(f"\nLocation: {agent_pos}")
    print("Percepts:", sensor_list)
    bump_flag = False
    scream_flag = False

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
        print("Bumped into wall.")
    sensor()

def shoot():
    global wumpus_alive, scream_flag
    print("Arrow fired.")
    hit = False
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = agent_pos[0]+dx, agent_pos[1]+dy
        if 0 <= nx < SIZE and 0 <= ny < SIZE and world[nx][ny] == "W":
            world[nx][ny] = ""
            wumpus_alive = False
            scream_flag = True
            hit = True
            print("Wumpus Hit!")
            break
    if not hit:
        print("Missed.")
    sensor()

def main():
    global SIZE, has_gold
    try:
        SIZE = int(input("Enter grid size: "))
        create_world(SIZE)
        print_environment()
        sensor()
        while True:
            cmd = input("\nW:up S:down A:left D:right G:grab F:shoot E:exit - Action: ").upper()
            if cmd == "W": move(-1,0)
            elif cmd == "S": move(1,0)
            elif cmd == "A": move(0,-1)
            elif cmd == "D": move(0,1)
            elif cmd == "G":
                if world[agent_pos[0]][agent_pos[1]] == "G":
                    has_gold = True
                    world[agent_pos[0]][agent_pos[1]] = ""
                    print("Gold grabbed.")
                else: print("No gold here.")
            elif cmd == "F": shoot()
            elif cmd == "E":
                print("Final Status: Win" if has_gold else "Final Status: Exit")
                break
    except (EOFError, KeyboardInterrupt):
        sys.exit()

if __name__ == "__main__":
    main()

