"""
SEE BATTLE v3.0 (Python Edition)
Adapted from Siyuan Zhao's original Java Battleship implementation (2023).
"""

import random
import string
import sys

RED = "\033[31m"
RESET = "\033[0m"
ALPHABET = string.ascii_uppercase


def print_banner() -> None:
    print("_____   |  _______________________________  _____ __ ")
    print("      \\ | /")
    print(f"     --{RED}(*){RESET}--         SEE BATTLE")
    print("_____ / | \\_________________________________________  ___ _")
    print("        |")


def print_manual() -> None:
    print("_____   |  _______________________________  _____ __ ")
    print("      \\ | /")
    print(f"     --{RED}(*){RESET}--             MANUAL")
    print("_____ / | \\_________________________________________  ___ _")
    print("        |")
    print("Welcome to SEE BATTLE!")
    print("- Choose a square grid size between 1 and 26.")
    print("- Place up to 2 hidden enemy ships on the board.")
    print("- Attack by entering a column letter (e.g., A) and a row number (e.g., 1).")
    print("- Type '#manual' at any prompt to view these instructions again.\n")

    sample_empty = [[" " for _ in range(3)] for _ in range(3)]
    render_board(sample_empty)

    print("\nBOMB MODE:")
    print("- Unlocked automatically when the map size is 10x10 or larger.")
    print("- Destroys a 3x3 area centered on your chosen target coordinate.\n")

    sample_bomb = [["X" for _ in range(3)] for _ in range(3)]
    sample_bomb[1][1] = f"{RED}X{RESET}"
    render_board(sample_bomb)
    print("Good luck!\n")


def render_board(board: list[list[str]]) -> None:
    size = len(board)
    header = "   " + " ".join(ALPHABET[:size])
    separator = "  +" + "-+" * size

    print(header)
    for r in range(size):
        print(separator)
        row_cells = "|".join(board[r])
        print(f"{r + 1:2d}|{row_cells}|")
    print(separator)


def prompt_input(prompt_text: str) -> str:
    while True:
        user_val = input(prompt_text).strip()
        if user_val.lower() in ("#manual", "#manuel"):
            print_manual()
            continue
        if user_val:
            return user_val


def get_valid_int(prompt_text: str, min_val: int, max_val: int, out_of_range_msg: str) -> int:
    while True:
        raw = prompt_input(prompt_text)
        try:
            value = int(raw)
            if min_val <= value <= max_val:
                return value
            print(out_of_range_msg)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_valid_col(size: int) -> int:
    while True:
        raw = prompt_input("Enter column letter (e.g., A): ").upper()
        if len(raw) == 1 and raw in ALPHABET[:size]:
            return ALPHABET.index(raw)
        print("Column does not exist on this map.")


def get_valid_row(size: int) -> int:
    return get_valid_int(
        f"Enter row number (1-{size}): ",
        1,
        size,
        "Row does not exist on this map.",
    ) - 1


def place_ship(ship_board: list[list[str]], length: int) -> bool:
    size = len(ship_board)
    attempts = 0
    max_attempts = 500

    while attempts < max_attempts:
        attempts += 1
        vertical = random.choice([True, False])
        start_main = random.randint(0, size - length)
        start_cross = random.randint(0, size - 1)

        coords = [
            (start_main + i, start_cross) if vertical else (start_cross, start_main + i)
            for i in range(length)
        ]

        if all(ship_board[r][c] == " " for r, c in coords):
            for r, c in coords:
                ship_board[r][c] = "X"
            return True

    return False


def play_round() -> None:
    print("Type '#manual' at any time to open the manual.")
    print_banner()
    print("Welcome!\n")

    size = get_valid_int(
        "Enter map size (1-26): ",
        1,
        26,
        "An integer between 1 and 26 is required.",
    )
    print(f"Map size set to {size}x{size}.\n")

    ship_board = [[" " for _ in range(size)] for _ in range(size)]
    player_board = [[" " for _ in range(size)] for _ in range(size)]
    render_board(player_board)

    ship1_len = get_valid_int(
        "Enter length of Ship #1: ",
        1,
        size,
        "Ship length must be between 1 and the map size.",
    )
    place_ship(ship_board, ship1_len)
    total_ship_cells = ship1_len
    print(f"Ship #1 placed (length: {ship1_len}).")

    add_second = prompt_input("Add a second ship? [y/n]: ").lower()
    if add_second == "y":
        ship2_len = get_valid_int(
            "Enter length of Ship #2: ",
            1,
            size,
            "Ship length must be between 1 and the map size.",
        )
        if place_ship(ship_board, ship2_len):
            total_ship_cells += ship2_len
            print(f"Ship #2 placed (length: {ship2_len}).")
        else:
            print("Could not find non-overlapping space for Ship #2. Continuing with 1 ship.")

    hits = 0

    # 3x3 Bomb Mode for maps 10x10 or larger
    if size >= 10:
        print(f"\n{RED}>> BOMB MODE UNLOCKED <<{RESET}")
        bomb_col = get_valid_col(size)
        bomb_row = get_valid_row(size)

        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = bomb_row + dr, bomb_col + dc
                if 0 <= nr < size and 0 <= nc < size:
                    if ship_board[nr][nc] == "X":
                        if player_board[nr][nc] != "X":
                            hits += 1
                        player_board[nr][nc] = "X"
                    else:
                        player_board[nr][nc] = "o"

        center_mark = "X" if ship_board[bomb_row][bomb_col] == "X" else "o"
        player_board[bomb_row][bomb_col] = f"{RED}{center_mark}{RESET}"

        render_board(player_board)
        print(f"{RED}>> The 3x3 bomb has been dropped! <<{RESET}\n")

    # Main Attack Loop
    while hits < total_ship_cells:
        col = get_valid_col(size)
        row = get_valid_row(size)

        if ship_board[row][col] == "X":
            if "X" in player_board[row][col]:
                msg = "Already hit that coordinate!"
            else:
                player_board[row][col] = "X"
                hits += 1
                msg = "Hit!!!"
        else:
            if "o" not in player_board[row][col]:
                player_board[row][col] = "o"
            msg = "Miss..."

        render_board(player_board)
        print(f"{msg} ({hits}/{total_ship_cells} ship segments destroyed)\n")

    print(f"\n{RED}*** All enemy ships have been destroyed! ***{RESET}\n")
    print_banner()
    print("\nAdapted from original Java implementation (2023).\n")


def main() -> None:
    while True:
        play_round()
        choice = prompt_input("Enter [e] to quit, or any other key to play again: ").lower()
        if choice == "e":
            print("Thanks for playing SEE BATTLE!")
            sys.exit(0)


if __name__ == "__main__":
    main()