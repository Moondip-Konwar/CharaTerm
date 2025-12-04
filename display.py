import os
import subprocess
import time
from typing import Literal

import utils


class DisplayManager:
    def __init__(
        self,
        leave_lines: int = 10,  # Number to lines to leave below the image; affects img height
        character: Literal["Tohru", "Sora"] = "Tohru",
        typewrite_delay: float = 0.05,  # Delay between each character
        clear_screen: bool = True,
        is_colored: bool = True,
    ) -> None:

        # Image Properties
        self.clear_screen: bool = clear_screen
        self.is_colored: bool = is_colored
        self.terminal_size: tuple[int, int] = os.get_terminal_size()
        self.img_height: int = self.terminal_size[1] - leave_lines

        print(self.terminal_size)
        print(self.img_height)

        # Character Properties
        self.character = character
        self.expressions_dir: str = os.path.join("assets", character)
        self.expression_images: list[str] = utils.get_files_in_dir(self.expressions_dir)

        # Reponse Properties
        self.typewrite_delay: float = typewrite_delay

    def render_ascii_image(self, image_path: str) -> None:
        colors = "full" if self.is_colored else "2"
        subprocess.run(
            [
                "chafa",
                "--format=symbols",
                "--symbols=all",
                f"--colors={colors}",
                f"--size={self.terminal_size[0] - 1}x{self.img_height}",
                image_path,
            ],
            capture_output=False,
        )

    def typewrite_text(self, text: str):
        for chr in text:
            time.sleep(self.typewrite_delay)
            print(chr, end="", flush=True)

    def process_response(
        self, response: str
    ) -> dict[str, str]:  # {emotion_image_path: str}
        result: dict[str, str] = {}
        response = response.strip()
        substrings: list[str] = response.split("[")

        for string in substrings:
            word = string.split(" ")[0]
            if word.endswith("]"):
                emotion = word.removesuffix("]")
                result[emotion] = " ".join(string.split(" ")[1:])

        return result

    def show_response(self, response: str):
        processed_reponse: dict[str, str] = self.process_response(response)
        print(processed_reponse)

        for key in processed_reponse:

            # Process key
            if key == "exec":
                command = processed_reponse[key]
                print("\nRequest to execute: ", command)
                run = input("Allow? (y/N): ")
                if run.lower() == "y" or run.lower() == "yes":
                    subprocess.run(command, shell=True)

            else:
                self._chatbot_respond(processed_reponse, key)

    def _chatbot_respond(self, processed_reponse, current_expression_image):
        # Clear
        if self.clear_screen:
            utils.clear_screen()
        print()  # Do not remove

        # Render Image
        emotion_image_path: str = os.path.join(
            self.expressions_dir, current_expression_image
        )
        self.render_ascii_image(emotion_image_path)
        print()

        # Render Text
        self.typewrite_text(
            f"{self.character.capitalize()}: {processed_reponse[current_expression_image]}"
        )

        # Delay before next emotion
        if (
            len(processed_reponse.keys()) > 1
            and current_expression_image != list(processed_reponse.keys())[-1]
        ):
            for _i in range(3):
                print(".", end="", flush=True)
                time.sleep(0.5)
        else:
            print()
