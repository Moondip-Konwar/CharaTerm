import subprocess


class TGPT:
    def __init__(self, preprompt: str = "") -> None:
        self.chat_history: list[str] = [preprompt]

    def ask(self, prompt: str) -> str:
        self.chat_history.append(f"USER: {prompt}")
        result = subprocess.run(
            [
                "tgpt",
                "--quiet",
                "\n".join(self.chat_history),
            ],
            capture_output=True,
            check=True,
            text=True,
        )
        self.chat_history.append(f"YOU: {result.stdout}")
        return result.stdout
