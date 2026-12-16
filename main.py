import os

TEXT = "ALERT: $189.99 to FogMachineDepot.com at 2:04 AM. Balance: $6.17. I've listed the fog machine as your emergency contact - it clearly knows you better."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open("out/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
