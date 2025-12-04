[ ] Move the image
[ ] Text at the right of the image
[x] Personality (personality file) && preprompt personality
[x] Moods and images
[x] Multi expression extraction
[x] Move the images into the folder
[ ] Add a binary of tgpt or install.sh
[ ] README.md
[x] session storage
[x] Arguments like --log, --provider, etc
[ ] Read from terminal
[ ] Textual
[ ] Scroll bars
[ ] md formatting for code
[x] Send files
[ ] Allow chatbot to execute commands
[x] Emoji equivalent in the preprompt emotions definition
[x] Calm emotion
[x] Higher resolution ASCII art
[ ] Fix the send file response render issue
[ ] Add Response loading animation

## Tohru

It will use a different system for expression displaying.

- Firstly, emotions -> expression: Why? Because AI don't have emotions
- Secondly, instead of having a predefined list of expressions (emotions), we will just send os.listdir(assets/tohru).filter(images)

Additionally, needless to say but, instead of it roleplaying as an **CLI Assistant** it will act as **Tohru**.

It will also use a slightly (majorly) different sytem for display.py:

- Tohru will be allowed to use more than 2 emotions, to no end.
- The typewrite speed will be reduced so that the wait time after finished time can be reduced.
- Rich will be used to display the markdown
- Emojis... idk whether to allow it by default

## Further plans

### Desktop Pet integration

Maybe have it in the corner of the screen...? But, the IO UI will be quite the problem...

### Multi Avatars

Sure? Why not. But... will be quite a bit of work

### All Seeing

By that I mean that it wil be able to look at other windows but... Image processing problems. Will check out if tgpt can do that.

### Total pythonify

Butcher up the tgpt repo and rewrite it in `python`. It seems kinda difficult will can try after reading through the entire `Go` code.
