from stats import count_words


def get_book_text(path_to_file):
    with open(path_to_file) as f:
        text = f.read()
    return text

def main():
    text = get_book_text("books/frankenstein.txt")
    print(f"Found {count_words(text)} total words")

    
main()