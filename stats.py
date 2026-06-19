def get_num_words(text: str) -> int:
    words = []
    words = text.split()
    words_counted = 0

    for word in words:
        words_counted += 1
    return words_counted

def get_num_letters(text: str) -> dict[str, int]:
    text = text.lower()
    symbols = {}
    
    for symbol in text:
        if  symbol not in symbols:
            symbols[symbol] = 1
            continue

        symbols[symbol] += 1
    return symbols

def sort_on(tuple_item: tuple[str, int]) -> tuple[int]:
    return tuple_item[1]

def char_dict_to_sorted_list(
    dictionary: dict[str, int]
    ) -> list[tuple[str, int]]:

    new_list = []

    for item in dictionary:
        god_damn_tuple = item, dictionary[item]
        new_list.append(god_damn_tuple)
    
    sorted_list = sorted(new_list, reverse=True, key=sort_on)
    return sorted_list






        
