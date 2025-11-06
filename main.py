from stats import count_words, count_characters, sort_char_dict;
import sys;

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()
    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(sys.argv[1])
    word_count = count_words(text)
    char_dict = count_characters(text)
    print(char_dict)
    sorted_char_dict = sort_char_dict(char_dict)
    print(f"Found {word_count} total words")
    for item in sorted_char_dict:
        print(f"{item['char']}: {item['num']}")

main()