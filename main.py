import os

# Pitch a Game in One Line: write the chosen 102-character pitch to /output/entry.txt.
SENTENCE = "You play a retired dragon who opens a tiny repair shop, fixing broken swords, hearts, and time itself."

def main():
    if len(SENTENCE) > 140:
        raise ValueError("entry must be 140 characters or fewer")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
