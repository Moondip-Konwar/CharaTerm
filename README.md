# CharaTerm

CharaTerm is a terminal chat program that renders animated character responses using ASCII art via `chafa`. It interacts with language model backends through the `tgpt` command-line tool, allowing you to switch providers without writing code or supplying any API keys. Character images and expressions are fully file-based, so everything runs locally without authentication.

## Features

- Terminal chat interface
- ASCII image rendering based on character expressions
- Supports multiple providers through `tgpt`
- Persistent chat sessions
- Optional color or black-and-white rendering
- Character-selectable assets and expressions

## Requirements

Before running, ensure the following command line tools are installed and available on the PATH:

- [`chafa`](https://github.com/hpjansson/chafa)
- [`tgpt`](https://github.com/aandrew-me/tgpt)

Refer to their respective repositories for installation instructions.

## Installation

Clone the repository:

```
git clone https://github.com/Moondip-Konwar/CharaTerm.git
cd CharaTerm
```

Install Python dependencies:

```
pip install -r requirements.txt
```

## Assets

CharaTerm expects the following directory structure:

```
assets/
  Tohru/
    <expression>.png
    preprompt/preprompt.txt
  Sora/
    <expression>.png
    preprompt/preprompt.txt
```

You are free to modify the expressions and preprompt according to your preferences.

## Usage

Run:

```
python3 main.py
```

Optional arguments:

```
--session        Path to a session log file (default: <character>_session.log)
--provider       isou | koboldai | sky | pollinations | phind (default: sky)
--character      Tohru | Sora (default: Tohru)
--color          colored | bw (default: color)
--dev            Enable development mode
```

Example:

```
python3 main.py --provider sky --character Tohru --color bw
```

## How It Works

1. Character selection determines the asset directory.
2. The response is parsed for expression tags.
3. Each expression triggers an ASCII image render using `chafa`.
4. The text is typewritten under the rendered image.
5. Chat history is stored and reloaded if a session file is provided.

## Screenshots

![](./assets/Readme/tohru_color.png)
![](./assets/Readme/tohru_bw.png)
![](./assets/Readme/sora_color.png)

## Provider Configuration

Providers (chatbot) are controlled using the `tgpt` command through `subprocess`. Refer to its documentation and help:

```
tgpt --help
```

## License

This project is released under the MIT License. See the LICENSE file for details.
