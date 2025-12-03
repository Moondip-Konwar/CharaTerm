import os
import time

import emotions
import utils


class DisplayManager:
    def __init__(
        self,
        leave_lines: int = 10,  # Number to lines to leave below the image; affects img height
        emotions_dir: str = "assets/emotions",
        typewrite_speed: float = 0.02,  # Delay between each character
        image_file_extension: str = "png",
    ) -> None:

        # Size Properties
        self.terminal_size: tuple[int, int] = os.get_terminal_size()
        self.img_height: int = self.terminal_size[1] - leave_lines

        # Image Properties
        self.emotions_dir: str = emotions_dir
        self.image_file_extension: str = image_file_extension

        # Reponse Properties
        self.parsed_response: dict[str, str] = {}
        self.typewrite_speed: float = typewrite_speed

    def render_ascii_image(self, emotion_image: str) -> None:
        emotion_image_path: str = os.path.join(self.emotions_dir, emotion_image)
        if not os.path.isfile(emotion_image_path):
            Exception(f"{emotion_image_path} is not a valid file.")
            return

        # cmd = f"jp2a --color --height={self.img_height} '{emotion_image_path}'"
        cmd = f"chafa --fill=block --symbols=block --size=x{self.img_height} '{emotion_image_path}'"
        _result = utils.run_command(
            cmd,
            capture_output=False,
            shell=True,
        )

    def typewrite_text(self, text: str):
        for chr in text:
            time.sleep(self.typewrite_speed)
            print(chr, end="", flush=True)

        print("")

    def show_response(self, response: str):
        self.parsed_response = emotions.parse_response(response)  # {emotion: str}
        print(self.parsed_response)

        for current_emotion in self.parsed_response:
            utils.clear_screen()
            print()  # Do not remove
            self.render_ascii_image(
                f"{current_emotion}_catpucchin.{self.image_file_extension}"
            )
            print()
            self.typewrite_text(self.parsed_response[current_emotion])
            if (
                len(self.parsed_response.keys()) > 1
                and current_emotion != list(self.parsed_response.keys())[-1]
            ):
                for _i in range(4):
                    time.sleep(1)
                    print(".", end="", flush=True)
