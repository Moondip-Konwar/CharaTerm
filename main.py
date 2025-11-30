import utils
from tgpt import TGPT

tgpt = TGPT()
size: tuple[int, int] = utils.get_size()

print(size[0], size[1])
while True:
    prompt = input("> ")
    print(tgpt.ask(prompt))
