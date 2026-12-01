# Funniest One-Line Programmer Horoscope - make.fun bounty entry
import os

LINE = "Venus enters your standup this week: someone will say almost done, and the stars confirm they have not started."

os.makedirs("/output", exist_ok=True)
os.chmod("/output", 0o755)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
