def word_count(words: str) -> str:
    words_list = words.split()
    return f"Found {len(words_list)} total words"


def char_count(words: str) -> dict:
    words = words.lower()
    chars = {}
    for char in words:
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1

    return chars


def sorted_list(chars: dict) -> list:
    return_list = []
    for c in chars:
        return_list.append(dict(char = c, num = chars[c]))
    
    return return_list


def sort_on(items: dict):
    return items["num"]

if __name__ == "__main__": 
    char_dict = char_count("this is a test!")
    return_list = sorted_list(char_dict)
    return_list.sort(reverse = True, key = sort_on)
    print(return_list)