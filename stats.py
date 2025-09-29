def get_num_words(text):
    words = text.split()
    num_words = len(words)
    return num_words

def get_num_characters(text):
    lower_case = text.lower()
    characters = {}
    for char in lower_case:
        if char in characters:
            characters[char] += 1
        else:
            characters[char] = 1
    return characters

def sort_on(characters):
    return characters["num"]

def sort_characters(characters):
    listed_characters = []
    for key in characters:
        if key.isalpha():
            value = characters[key]
            new_dict = {"char": key, "num": value}
            listed_characters.append(new_dict)  
    listed_characters.sort(reverse = True, key = sort_on)
    return listed_characters