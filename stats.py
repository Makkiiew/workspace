def count_words(text):
    words = text.split()
    return len(words)

def count_char(text):
    char_count = {}
    for char in text.lower():
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sorted_char_count(char_count):
    sorted_list = []
    for char, count in char_count.items():
        if char.isalpha():
            sorted_list.append({"char": char, "num": count})
    
    def sort_on(char_count):
        return char_count["num"]
    
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list  



    