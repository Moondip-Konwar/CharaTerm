from tgpt import TGPT

tgpt = TGPT()
while True:
    prompt = input("> ")
    print(tgpt.ask(prompt))
