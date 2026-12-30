import os

SENTENCE = "Sorry, I saw you waving in my mirror, but the lady balancing a soup pot had just yanked the cord twice and my timetable said braking for both of you would leave me explaining myself at the depot."

def main():
    print(SENTENCE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
