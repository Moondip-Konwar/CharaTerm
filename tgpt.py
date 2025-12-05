import os
import subprocess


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

    def ask(
        self,
        prompt: str,
        is_system_prompt: bool = False,
        is_reply_required: bool = True,
    ) -> str:
        if is_system_prompt:
            self.chat_history.append(f"SYSTEM: {prompt}")
        else:
            self.chat_history.append(f"USER: {prompt}")

        response = ""
        if is_reply_required:
            result = subprocess.run(
                ["tgpt", "--quiet", "\n".join(self.chat_history)],
                text=True,
                capture_output=True,
            )
            if result.stderr:
                print(
                    f"ERROR stderr:{result.stderr} stdout:{result.stdout}. Try using another provider."
                )

            response = result.stdout
            self.chat_history.append(f"YOU: {response}")
        self.save_session()
        return response

    def save_session(self) -> None:
        if self.session_file:
            with open(self.session_file, "w") as file:
                file.write("\n".join(self.chat_history))

    def load_session(self) -> None:
        if self.session_file:
            if os.path.exists(self.session_file):
                with open(self.session_file, "r") as file:
                    self.chat_history = file.readlines()
