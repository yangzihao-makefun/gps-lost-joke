import os

# The GPS joke: the comedy is the calm, confident navigation voice
# admitting it has given up while still sounding in charge.
# One line only, because a real GPS unit never explains itself.
# "Recalculating" is the setup every driver already knows.
# Naming roads already passed is the confession.
# The punchline keeps both parties pretending someone leads.
# No extra lines: the entry gate allows at most 200 characters.

LINE = (
    "Recalculating... and honestly, at this point I am just naming roads "
    "you have already passed so we both feel like someone is in charge."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
