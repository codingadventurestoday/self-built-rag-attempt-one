from process_request import new_format
from remove_whitespace import remove_whitespace

def ranking_movies(data, title):
    result = []
    seen_movies = set()
    
    for movie in data:
        movie_name = movie["title"]
        
        # remove punciation from query and movies
        new_title = new_format(title).split(" ")
        new_movie = new_format(movie_name).split(" ")

        # remove whitespace and stop words
        token_title = remove_whitespace(new_title)
        token_movie = remove_whitespace(new_movie)
       
        
        for token in token_title:
            for wrd in token_movie:
                if token.lower() in wrd.lower():
                    if movie_name not in seen_movies:
                        result.append((movie_name, movie['id']))
                        seen_movies.add(movie_name)
                else:
                    continue
    # sort by movie id
    result.sort(key= lambda x: x[1])

    return result[:5]