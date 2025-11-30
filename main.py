import os
import subprocess

import utils
from tgpt import TGPT

tgpt = TGPT()
size: tuple[int, int] = os.get_terminal_size()


print(size[0], size[1])
img = os.path.expanduser("~/Documents/Untitled.png")
while True:
    cmd = f"jp2a --color --width={size[1]} '{img}'"

    prompt = input("> ")
    utils.clear_screen()
    result = subprocess.run(
        cmd,
        check=True,
        capture_output=True,
        text=True,
        shell=True,
    )
    print(result.stdout)
    print(tgpt.ask(prompt))
