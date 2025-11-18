import string

def new_format(data):
    punctuation = string.punctuation

    table = data.maketrans('', '',punctuation)
    cleaned_text = data.translate(table)

    return cleaned_text