import os

SENTENCE = "Sorry, I saw you raise your hand in my mirror but the lady with the soup pot had just pulled the cord twice and my schedule said if I braked for both of you I'd be the one explaining myself at the depot."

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
