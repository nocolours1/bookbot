def get_book_text(filepath):
    with open(filepath) as f:
        text = f.read()
    return text

def get_word_count(text):
    words = text.split()
    num_words = len(words)
    return num_words

def main():
    text = get_book_text("books/frankenstein.txt")
    num_words = get_word_count(text)
    print(f"Found {num_words} total words")

main()