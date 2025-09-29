import sys
from stats import get_num_words
from stats import get_num_characters
from stats import sort_characters

def get_book_text(filepath):
    with open(filepath) as f:
        text = f.read()
    return text

def main():
    if len(sys.argv)< 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(sys.argv[1])
    num_words = get_num_words(text)
    num_characters = get_num_characters(text)
    sorted_characters = sort_characters(num_characters)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_characters:
        print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")

main()