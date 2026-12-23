import os

ENTRY = "Hamster-fi. My router's hamster asked for a union rep."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(ENTRY)
