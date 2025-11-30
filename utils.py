import subprocess


def run_command(args: list[str] | str) -> str:
    if isinstance(args, str):
        args = args.split(" ")
    result = subprocess.run(args, check=True, capture_output=True, text=True)
    if result.stderr:
        Exception(result.stderr)
    return result.stdout


def get_size() -> tuple[int, int]:
    size: list[str] = run_command(["stty", "size"]).strip().split(" ")
    width = int(size[0])
    height = int(size[1])
    return (width, height)


def move_cursor(row: int, col: int):
    print(f"\033[{row};{col}H", end="")


def clear_screen():
    # Clears screen AND moves cursor to top-left
    # \033[K = clear to end of line.
    print("\033[2J\033[1;1H", end="")
