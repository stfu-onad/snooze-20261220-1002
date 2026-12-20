import os

# One-line text from the alarm clock after the fifth snooze (<140 chars).
LINE = (
    "fifth snooze. it's me, 6am — the one you promised a run and a shower. "
    "your 9am asked 'still coming?' and i said lol"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
