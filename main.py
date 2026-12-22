# The excuse is assembled from the four beats of the scene: the name,
# the 1:13 a.m. opening, the deleted "haha", and the rehearsal.
import os

NAME = "Maya"
OPENED_AT = "1:13 a.m."
REPLY = '"haha"'
REPLY_SPEED = "four seconds"


def build_line():
    return (
        f"Sorry, {NAME}—I opened it at {OPENED_AT}, typed {REPLY} in "
        f"{REPLY_SPEED}, deleted it for looking too keen, and have been "
        "rehearsing casual ever since."
    )


def main():
    line = build_line()
    assert 1 <= len(line) <= 240, len(line)
    assert line.count(".") >= 1 and "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
