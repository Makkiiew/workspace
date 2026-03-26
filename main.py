import sys
from stats import count_words, count_char, sorted_char_count


#def get_book_text(path_to_file):
#    with open(path_to_file) as f:
#        text = f.read()
#    return text

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    with open(book_path) as f:
        text = f.read()

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(text)} total words")
    print("----------- Character Count ------")
    for item in sorted_char_count(count_char(text)):
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()
