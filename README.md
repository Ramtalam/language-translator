# 🌍 Language Translator

A simple Python program that translates text into more than 100 languages.
Type a sentence in any language and it detects the language for you, then translates it.

Every translation is saved to `translations.txt`.

## Run on your computer

1. Install Python 3.8 or newer.
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run it:
   ```bash
   python translator.py
   ```

## Run in Google Colab

Open `translator_colab.ipynb` in [Google Colab](https://colab.research.google.com/) and run the cells from top to bottom.

## Example

```
=== Language Translator ===
Translate into which language? (e.g. french, hindi, ja): french
Translating into French.

You: Good morning, how are you?
French: Bonjour, comment allez-vous ?
```

## Commands

| Type | What it does |
|------|--------------|
| `lang` | Change the language you translate into |
| `list` | Show all supported languages |
| `quit` | Exit the program |

## How it works

The program uses the [deep-translator](https://pypi.org/project/deep-translator/) library,
which sends your text to Google Translate and returns the result.
No API key is needed, but an internet connection is required.

## License

MIT
