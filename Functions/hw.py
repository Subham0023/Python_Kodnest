def add_movie(movie_title, available_movies):
    if movie_title not in available_movies:
        available_movies.append(movie_title)
def search_movie(movie_title, available_movies):
    if movie_title in available_movies:
        print(f"'{movie_title}' is available in the collection.")
    else:
        print(f"Sorry, '{movie_title}' is not available in the collection.")
def view_movies(available_movies):
    print("Available movies:", available_movies)


movies_collection = ['The Matrix', 'Interstellar', 'The Godfather']
view_movies(movies_collection)
add_movie('Inception', movies_collection)
view_movies(movies_collection)
search_movie('The Matrix', movies_collection)
search_movie('Dune', movies_collection)