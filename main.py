# funniest-one-line-programmer-horoscope
import os

LINE = "Venus enters your standup this week: someone will say almost done, and the stars confirm they have not started."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    # /output is a mount point: do not chmod it, only files inside it
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)

# Run the entry writer
write_entry()
