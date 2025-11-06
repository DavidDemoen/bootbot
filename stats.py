def count_words(text):
    return len(text.split())


def count_characters(text):
    char_dict = {}

    for char in text:
        char_lower = char.lower()
        if char_lower not in char_dict:
            char_dict[char_lower] = 1
        else:
            char_dict[char_lower] += 1
    
    return char_dict

def sort_on(list):
    return list["num"]

def sort_char_dict(char_dict):
    char_list = []
    for key, value in char_dict.items():
        if value == 0:
            continue
        new_dict = {"char": key, "num" : value}
        char_list.append(new_dict)
    char_list.sort(reverse=True, key=sort_on)
    return char_list
