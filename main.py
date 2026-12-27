import os

# One line, at most 160 characters: the funniest excuse for a late reply.
LINE = "Sorry for the late reply — I read your message in my head, answered it there, and genuinely believed I'd sent it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
