import utils
from tgpt import TGPT

tgpt = TGPT()
size: list[str] = utils.run_command(["stty", "size"]).strip().split(" ")
width = int(size[0])
height = int(size[1])

print(width, height)
while True:
    prompt = input("> ")
    print(tgpt.ask(prompt))
