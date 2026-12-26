import os

# One-line entry: the alarm clock writes the excuse note.
LINE = "Dear boss, I rang at 7:00 sharp, but he negotiated like a hostage, hit snooze nine times, and called it 'strategic rest' -- blame the man, I did my job."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
