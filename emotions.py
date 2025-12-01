class Emotion:
    SMILE: str = "smile"
    LAUGH: str = "laugh"
    RELIEF: str = "relief"
    PANIC: str = "panic"
    SCARED: str = "scared"
    SURPRISED: str = "surprised"
    ANGRY: str = "angry"
    THINKING: str = "thinking"
    CRY: str = "cry"
    _CALM: str = "calm"  # In consideration; Will be same as relief.


EMOTIONS: list[str] = [
    Emotion.SMILE,
    Emotion.LAUGH,
    Emotion.RELIEF,
    Emotion.PANIC,
    Emotion.SCARED,
    Emotion.SURPRISED,
    Emotion.ANGRY,
    Emotion.THINKING,
    Emotion.CRY,
]


def clean_emotion(word: str) -> str:
    # [emotion] -> emotion
    return word.removesuffix("]").removeprefix("[")


def is_emotion(word: str) -> bool:
    if word.startswith("[") and word.endswith(
        "]"
    ):  # Additional check against stuff like angry]
        return clean_emotion(word) in EMOTIONS
    return False


def parse_response(response: str) -> dict[str, str]:
    # [emotion]... ... [emotion] .. .... -> {emotion: "... ...", emotion: "... ..."}
    words: list[str] = response.split(" ")
    result: dict[str, str] = {}
    current_emotion: str = "Init"

    for word in words:
        if is_emotion(word):
            print(f"{word} is emotion")
            current_emotion = clean_emotion(word)
            print(f"current_emotion is set to {current_emotion}")
            continue
        if not current_emotion in result:
            result[current_emotion] = ""
            print(f"Initialised new current emotion {current_emotion}")

        result[current_emotion] += " " + word

    for key in result.keys():
        result[key] = result[key].strip()
    return result
