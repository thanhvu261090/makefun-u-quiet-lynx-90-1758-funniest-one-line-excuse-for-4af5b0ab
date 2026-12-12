import os

# One line, under 200 characters: appliance as culprit, terms-of-service as twist.
ENTRY = "Sorry I'm late — my smart fridge locked itself for a software update, held my keys hostage inside, and only released them after I agreed to its new 25-page terms."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
