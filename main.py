import argparse
import os
from pathlib import Path

from display import DisplayManager
from tgpt import TGPT

# Initialize DisplayManager
display_manager = DisplayManager()

# Initialize TGPT
preprompt_file_path: str = os.path.join(
    display_manager.expressions_dir, "preprompt", "preprompt.txt"
)
preprompt = ""
if os.path.exists(preprompt_file_path):
    with open(preprompt_file_path, "r") as file:
        preprompt = file.read()
tgpt = TGPT(provider="sky", preprompt=preprompt)


# Prompt
def parse_prompt(prompt: str) -> str:

    # SEND |apple.txt|
    if prompt.startswith("SEND"):
        path: str = prompt.split("|")[1]
        with open(path, "r") as file:
            content = file.read()
        prompt = f"{path}:\n{content}\n" + " ".join(prompt.split("|")[2:])

    return prompt


# Arguments
def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="cli-chimera",
    )
    parser.add_argument("--session", type=Path, help="Path to the session log file")
    parser.add_argument(
        "--provider",
        type=str,
        help="Select a provider. You can view the available providers by using tgpt --help",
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
    args = parser.parse_args()
    if args.session:
        tgpt.session_file = args.session
        if os.path.exists(args.session):
            tgpt.load_session()
    if args.provider:
        tgpt.set_provider(args.provider)
    if args.color:
        display_manager.is_colored = True if args.color == "colored" else False
    if args.dev:
        display_manager.clear_screen = False


# Init
def init():
    # Arguments
    parse_arguments()

    # Greeting
    response = tgpt.ask(
        "The user just started the program. Do a greeting.", is_system_prompt=True
    )
    display_manager.show_response(response)


# Main loop
def main():
    init()
    while True:
        prompt = input("\n>> ")
        prompt = parse_prompt(prompt)
        reponse = tgpt.ask(prompt)
        display_manager.show_response(reponse)


if __name__ == "__main__":
    main()
