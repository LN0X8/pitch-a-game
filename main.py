import os

SENTENCE = "You play a retired dragon who opens a tiny repair shop, fixing broken swords, hearts, and time itself."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
