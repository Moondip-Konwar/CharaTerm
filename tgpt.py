import os

import utils


class TGPT:
    def __init__(
        self,
        preprompt: str = "",
        provider: str = "phind",
        session_file: str | None = None,
    ) -> None:

        # Variables
        self.chat_history: list[str] = [preprompt]
        self.session_file = session_file

        # Setup funcs
        self.load_session()
        self.set_provider(provider)

    def set_provider(self, provider: str):
        os.environ["AI_PROVIDER"] = provider

    def ask(self, prompt: str) -> str:
        self.chat_history.append(f"USER: {prompt}")
        result = utils.run_command(
            ["tgpt", "--quiet", "\n".join(self.chat_history)], shell=False
        ).stdout
        self.chat_history.append(f"YOU: {result}")
        self.save_session()
        return result

    def save_session(self) -> None:
        if self.session_file:
            with open(self.session_file, "w") as file:
                file.write("\n".join(self.chat_history))

    def load_session(self) -> None:
        if self.session_file:
            with open(self.session_file, "r") as file:
                self.chat_history = file.readlines()
