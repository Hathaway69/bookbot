def get_num_words(string):
    word_count = len(string.split())
    return word_count
def get_char_count(string):
    char_count = {}
    for char in string.lower():
        if char not in char_count:
            char_count[char] = 1
        else:
            char_count[char] = char_count[char] + 1
    return char_count

def sortbynum(item):
    return item["num"]


def sort_dict(dictionary):
    list_of_dict = []
    for key in dictionary:
        list_of_dict.append({"char": key, "num": dictionary[key]})
    list_of_dict.sort(reverse=True, key=sortbynum)
    return list_of_dict
