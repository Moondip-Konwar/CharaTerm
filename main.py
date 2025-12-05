import argparse
import os
from pathlib import Path
from random import choices

from display import DisplayManager
from tgpt import TGPT

# Defaults
provider: str = "sky"
character: str = "Tohru"
is_colored: bool = True
clear_screen: bool = True
session_file: str = "session.log"


# Arguments
def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="cli-chimera",
    )
    parser.add_argument("--session", type=Path, help="Path to the session log file")
    parser.add_argument(
        "--provider",
        type=str,
        help="Select a provider. Available providers to use: isou, koboldai, sky, pollinations and phind. You can view the available providers by using tgpt --help",
    )
    parser.add_argument(
        "--character",
        default="Tohru",
        choices=["Tohru", "Sora"],
        type=str,
        help="Character to chat with.",
    )
    parser.add_argument(
        "--color",
        type=str,
        choices=["colored", "bw"],
        help="Color pallete of the image.",
    )
    parser.add_argument(
        "--dev",
        help="Enable dev mdoe.",
    )

    # Parse args
    global character, provider, is_colored, clear_screen

    args = parser.parse_args()
    if args.session:
        tgpt.session_file = args.session
        if os.path.exists(args.session):
            tgpt.load_session()
    if args.character:
        character = args.character
    if args.provider:
        provider = args.provider
    if args.color:
        is_colored = True if args.color == "colored" else False
    if args.dev:
        clear_screen = False


# Initialize DisplayManager
display_manager: DisplayManager = DisplayManager(
    is_colored=is_colored, clear_screen=clear_screen, character=character
)

# Load Preprompt
preprompt_file_path: str = os.path.join(
    display_manager.expressions_dir, "preprompt", "preprompt.txt"
)
preprompt: str = ""
if os.path.exists(preprompt_file_path):
    with open(preprompt_file_path, "r") as file:
        preprompt = file.read()

# Initialize TGPT
tgpt: TGPT = TGPT(provider=provider, preprompt=preprompt, session_file=session_file)


# Init
def init():
    # Arguments
    parse_arguments()

    # Greeting
    response = tgpt.ask(
        "The user just started the program. Do a greeting.", is_system_prompt=True
    )
    display_manager.show_response(response)


# Prompt
def parse_prompt(prompt: str) -> str:

    # SEND |apple.txt|
    if prompt.startswith("SEND"):
        path: str = prompt.split("|")[1]
        with open(path, "r") as file:
            content = file.read()
        prompt = f"{path}:\n{content}\n" + " ".join(prompt.split("|")[2:])

    return prompt


# Main loop
def main():
    init()
    while True:
        prompt = input("\n>> ")
        prompt = parse_prompt(prompt)
        reponse = tgpt.ask(prompt)
        display_manager.show_response(reponse)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        tgpt.ask(
            "The user closed the program.",
            is_system_prompt=True,
            is_reply_required=False,
        )
        print("\nExiting program...")
