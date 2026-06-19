import sys
from stats import(
    get_num_words, 
    get_num_letters, 
    char_dict_to_sorted_list,
)

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path: str = sys.argv[1]

    text: str = get_book_text(path)
    total_words: int = get_num_words(text)
    symbol_dict: dict[str, int] = get_num_letters(text)
    sorted_only_letters: list[tuple[str, int]] = char_dict_to_sorted_list(symbol_dict)

    print_report(path, total_words, sorted_only_letters)

def get_book_text(path_to_file: str) -> str:
    with open(path_to_file) as book:
        book_contents = book.read()
    return book_contents


def print_report(
    path_to_file: str, word_count: int, sorted_list: list[tuple[str, int]]
    ) -> None:
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for lists in sorted_list:
        if lists[0].isalpha():
            print(f"{lists[0]}: {lists[1]}")
    print("============= END ===============")


main()