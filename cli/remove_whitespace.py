from nltk.stem import PorterStemmer

path_file = "data/stopwords.txt"

with open(path_file, "r") as f:
    stop_words = f.read().split()

def remove_whitespace(data):
    stemmer = PorterStemmer()

    removed_whitespace = [char for char in data if not char.isspace()]
    removed_stopped = [word for word in removed_whitespace if word not in stop_words]
    return_data = [stemmer.stem(token) for token in removed_stopped]
    return return_data

