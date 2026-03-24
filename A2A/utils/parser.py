def extract_numbers(text:str):
    return [int(word) for word in text.split() if word.isdigit()]