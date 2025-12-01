from display import DisplayManager
from tgpt import TGPT

# Initialize TGPT
with open("preprompt.txt", "r") as file:
    preprompt = file.read()
tgpt = TGPT(provider="sky", preprompt=preprompt)

# Initialize DisplayManager
display_manager = DisplayManager()


# Initial greeting on statup
def init():
    response = tgpt.ask("The terminal just started up. Do a greeting.")
    display_manager.show_response(response)


# Main loop
def main():
    init()
    while True:
        prompt = input("> ")
        reponse = tgpt.ask(prompt)
        display_manager.show_response(reponse)


if __name__ == "__main__":
    main()
