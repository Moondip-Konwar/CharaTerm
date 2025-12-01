import os

import utils


class TGPT:
    def __init__(self, preprompt: str = "", provider: str = "phind") -> None:
        self.chat_history: list[str] = [preprompt]
        os.environ["AI_PROVIDER"] = provider

    def ask(self, prompt: str) -> str:
        self.chat_history.append(f"USER: {prompt}")
        result = utils.run_command(
            ["tgpt", "--quiet", "\n".join(self.chat_history)]
        ).stdout
        self.chat_history.append(f"YOU: {result}")
        return result
