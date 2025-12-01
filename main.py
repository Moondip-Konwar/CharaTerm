import os
import subprocess
import time

import utils
from tgpt import TGPT

# Initialize TGPT
with open("preprompt.txt", "r") as file:
    preprompt = file.read()
tgpt = TGPT(provider="sky", preprompt=preprompt)


# Initialize Image properties
img = os.path.expanduser("~/Documents/Untitled.png")
size: tuple[int, int] = os.get_terminal_size()
img_width = size[0]
img_height = size[1]

# Main loop
def main():
    while True:
        cmd = f"jp2a --color --height={img_height - 8} '{img}'"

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

if __name__ == '__main__':
    main()
