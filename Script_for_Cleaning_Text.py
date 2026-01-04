import re
import pyperclip

def clean_llm_response(text: str) -> str:
    # 1) Remove Perplexity-style citations: [web:1], [page:2], [file:3], etc.
    text = re.sub(r'\[[a-zA-Z]+:\d+\]', '', text)

    # 2) Remove plain bracketed references like [1], [23], [a], if you want them gone too:
    text = re.sub(r'\[[^\]]*?\]', '', text)

    # 3) Replace markdown links [label](url) with just "label"
    #    Do this AFTER step 2 if you keep that line; otherwise remove step 2 above.
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)

    # 4) Optional: collapse multiple spaces and tidy up newlines
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n\s+\n', '\n\n', text)

    return text.strip()

if __name__ == "__main__":
    # Read from clipboard
    raw = pyperclip.paste()
    cleaned = clean_llm_response(raw)

    # Put cleaned text back on clipboard and print
    pyperclip.copy(cleaned)
    print("Cleaned text:\n")
    print(cleaned)
