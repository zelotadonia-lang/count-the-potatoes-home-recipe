import os

LINE = (
    "Uncle's roast potatoes: parboil 8 minutes, shake them rough in "
    "the pot, roast in hot duck fat, and count them at the table "
    "because thieves live here."
)


def main():
    # The gate takes one text of 1 to 200 characters. Check the line
    # before writing so a stray edit cannot ship an invalid entry.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-empty line")
    if len(LINE) > 200:
        raise ValueError("entry is longer than 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
