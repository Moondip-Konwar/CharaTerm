import argparse
from pathlib import Path

from display import DisplayManager
from server import SocketChatServer
from tgpt import TGPT

# Initialize TGPT
with open("preprompt.txt", "r") as file:
    preprompt = file.read()
tgpt = TGPT(provider="sky", preprompt=preprompt)

# Initialize DisplayManager
display_manager = DisplayManager()

# Initialize SocketChatServer
socket_server = SocketChatServer()


# Prompt
def parse_prompt(prompt: str) -> str:

    # SEND |apple.txt\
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
    parser.add_argument(
        "--session", default=None, type=Path, help="Path to the session log file"
    )
    parser.add_argument(
        "--provider",
        default=None,
        type=str,
        help="Select a provider. You can view the available providers by using tgpt --help",
    )
    args = parser.parse_args()
    if args.session:
        tgpt.session_file = args.session
    if args.provider:
        tgpt.set_provider(args.provider)


# Init
def init():
    # Socket server
    socket_server.setup()
    assert socket_server.sock is not None
    socket_server.conn, _ = socket_server.sock.accept()
    print("[Server] Client connected.")

    # Arguments
    parse_arguments()

    # Greeting
    response = tgpt.ask("The terminal just started up. Do a greeting.")
    display_manager.show_response(response)


# Main loop
def main():
    init()
    while True:
        # prompt = input("> ")
        prompt = socket_server.receive_message()
        prompt = parse_prompt(prompt)
        reponse = tgpt.ask(prompt)
        display_manager.show_response(reponse)


if __name__ == "__main__":
    main()
