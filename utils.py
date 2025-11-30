import subprocess


def run_command(args: list[str]) -> str:
    result = subprocess.run(args, check=True, capture_output=True, text=True)
    if result.stderr:
        Exception(result.stderr)
    return result.stdout


def get_size() -> tuple[int, int]:
    size: list[str] = run_command(["stty", "size"]).strip().split(" ")
    width = int(size[0])
    height = int(size[1])
    return (width, height)
