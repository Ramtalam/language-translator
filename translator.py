"""
Language Translator - type a sentence and get it translated.

Setup (one time):
    pip install deep-translator

Run:
    python translator.py

Commands while running:
    lang     change the language you translate into
    list     show all supported languages
    quit     exit
"""

from deep_translator import GoogleTranslator

HISTORY_FILE = "translations.txt"


def pick_language(languages):
    while True:
        choice = input("Translate into which language? (e.g. french, hindi, ja): ").strip().lower()
        if choice in languages:
            return languages[choice]
        if choice in languages.values():
            return choice
        if choice == "list":
            print(", ".join(sorted(languages)) + "\n")
        else:
            print("Sorry, I don't know that language. Type 'list' to see them all.\n")


def main():
    languages = GoogleTranslator().get_supported_languages(as_dict=True)  # {"french": "fr", ...}
    names = {code: name for name, code in languages.items()}

    print("=== Language Translator ===")
    print("Type 'lang' to change language, 'list' to see languages, 'quit' to exit.\n")
    target = pick_language(languages)
    print(f"Translating into {names[target].title()}.\n")

    with open(HISTORY_FILE, "a", encoding="utf-8") as history:
        while True:
            text = input("You: ").strip()
            if not text:
                continue
            command = text.lower()
            if command == "quit":
                break
            if command == "list":
                print(", ".join(sorted(languages)) + "\n")
                continue
            if command == "lang":
                target = pick_language(languages)
                print(f"Translating into {names[target].title()}.\n")
                continue

            try:
                result = GoogleTranslator(source="auto", target=target).translate(text)
            except Exception as e:
                print(f"Translation failed (check your internet): {e}\n")
                continue

            print(f"{names[target].title()}: {result}\n")
            history.write(f"{text}  ->  [{target}] {result}\n")
            history.flush()

    print(f"Goodbye! Your translations are saved in {HISTORY_FILE}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
