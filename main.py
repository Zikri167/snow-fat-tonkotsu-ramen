import os

ENTRY = "Boil pork trotters, neck bones 8h, blend back fat till milky; season 350ml with 30ml shoyu tare, 5ml mayu; thin straight noodles 45s, chashu, ajitama, kikurage; grate frozen back fat atop like snow."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
