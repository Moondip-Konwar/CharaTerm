import os
import subprocess
import time

import utils
from tgpt import TGPT

tgpt = TGPT()
size: tuple[int, int] = os.get_terminal_size()


print(size[0], size[1])
img = os.path.expanduser("~/Documents/Untitled.png")
while True:
    cmd = f"jp2a --color --width={size[0] // 1.5} '{img}'"

    prompt = input("\n> ")
    utils.clear_screen()
    result = subprocess.run(
        cmd,
        check=True,
        capture_output=True,
        text=True,
        shell=True,
    )
    print(result.stdout)
    response = tgpt.ask(prompt).strip()
    print("Chatbot: ", end="")
    for chr in range(len(response)):
        time.sleep(0.02)
        print(response[chr], end="", flush=True)
