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
    """Helper to get valid x, y coordinates from user."""
    while True:
        try:
            inp = input(prompt).split()
            if len(inp) != 2:
                print("Please enter exactly two numbers (e.g., '1 2').")
                continue
            x, y = map(int, inp)
            if 0 <= x < SIZE and 0 <= y < SIZE:
                if [x, y] == agent_pos:
                    print("Cannot place items on Agent's starting position (0,0).")
                    continue
                return x, y
            print(f"Coordinates must be between 0 and {SIZE-1}.")
        except ValueError:
            print("Invalid input. Use integers.")

def create_world(size):
    global world
    world = [["" for _ in range(size)] for _ in range(size)]
    
    # 1. Place Wumpus (*)
    print("\n--- Environment Setup ---")
    wx, wy = get_valid_coords("Enter Wumpus (*) coordinates (row col): ")
    world[wx][wy] = "W"
    
    # 2. Place Gold (0)
    while True:
        gx, gy = get_valid_coords("Enter Gold (0) coordinates (row col): ")
        if world[gx][gy] == "":
            world[gx][gy] = "G"
            break
        print("That spot is already occupied!")

    # 3. Place Pits (x)
    try:
        num_pits = int(input("How many Pits (x) do you want to place? "))
    except ValueError:
        num_pits = 0
        
    for i in range(num_pits):
        while True:
            px, py = get_valid_coords(f"Enter coordinates for Pit {i+1} (row col): ")
            if world[px][py] == "":
                world[px][py] = "P"
                break
            print("That spot is already occupied!")

# ... (Keep your existing init_display, display, sensor, move, check, grab, shoot functions) ...

def main():
    global SIZE
    print("WUMPUS WORLD (Manual Setup)")
    try:
        SIZE = int(input("Enter grid size (e.g., 4): "))
    except ValueError:
        print("Invalid size")
        return
    
    # Call the new manual world creator
    create_world(SIZE)
    
    init_display()
    display()
    sensor()
    
    while True:
        print("\nControls: [W->up, S->down, A->left, D->right, G->grab, F->shoot, E->exit]")
        key = input("Action: ").upper()
        if key == "W": move(-1,0)
        elif key == "S": move(1,0)
        elif key == "A": move(0,-1)
        elif key == "D": move(0,1)
        elif key == "G": grab()
        elif key == "F": shoot()
        elif key == "E":
            print("YOU WON" if has_gold else "EXITED")
            break
        else:
            print("Invalid key")

if __name__ == "__main__":
    main()

