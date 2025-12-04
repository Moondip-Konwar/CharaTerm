import os


def move_cursor(row: int, col: int):
    print(f"\033[{row};{col}H", end="")


def clear_screen():
    # Clears screen AND moves cursor to top-left
    # \033[K = clear to end of line.
    print("\033[2J\033[1;1H", end="")


def get_files_in_dir(dir) -> list[str]:
    result: list[str] = []
    for item in os.listdir(dir):
        path = os.path.join(dir, item)
        if os.path.isfile(path):
            result.append(item)

    return result
