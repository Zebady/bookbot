import sys
from stats import (
    word_count, 
    char_count, 
    sorted_list, 
    sort_on
)

def get_book_text(filepath):
    try:
        with open(filepath) as f:
            return f.read()
    except:
        return ""


def main():
    file_location = sys.argv[1]
    book = get_book_text(file_location)

    char_dict = char_count(book)
    char_list = sorted_list(char_dict)
    char_list.sort(reverse = True, key = sort_on)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_location}...")
    print("----------- Word Count ----------")
    print(word_count(book))
    print("--------- Character Count -------")
    for char in char_list:
        if char['char'].isalpha():
            print(f"{char['char']}: {char['num']}")
    print("============= END ===============")


if __name__ == "__main__": 
    if not len(sys.argv) == 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    main()