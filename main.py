import os


def get_line():
    # One legible detail: one coat photographed in three dog sizes.
    parts = [
        "3% left. You photographed one coat",
        "in three dog sizes today",
        "and charged me once:",
        "I am not the only one running on fumes.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
