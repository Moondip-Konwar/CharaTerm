import subprocess


def run_command(args: list[str]) -> str:
    result = subprocess.run(args, check=True, capture_output=True, text=True)
    if result.stderr:
        Exception(result.stderr)
    return result.stdout
