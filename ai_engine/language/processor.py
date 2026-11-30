def process_text(text):
    if not text:
        return "No input received"

    text = text.strip().lower()

    print("Processed Text:", text)

    return text
