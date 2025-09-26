import json

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
DATABASE_FILE = "data.json"
MAXRATING = 10
MINRATING = 1


def get_movies() -> dict:
    """
    Tries to open the Json file with the movie data.
    If the file doesnt exist, an error msg is printed.
    Error is printed , when the Json file is not readable
    """

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(RED + "Warning: Json Database not found. New Database will be created.")
        return {}
    except json.JSONDecodeError:
        print(RED + "Error: Json file is corrupt or not readable. New Database will be created.")
        return {}


def save_movies(movies) -> None:
    """
    Saves a movie to the movies database.
    Opens the Json file and tries to store a new movie.
    The function doesn't need to validate the input.
    """

    try:
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(movies, file, indent=4)
    except Exception as e:
        print(RED + f"Unable to safe Json file: {e}")


def add_movie(title, year, rating):
    """
    Adds a movie to the movies database.
    Loads the information from the JSON file, add the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movies = get_movies()

    if title in movies:
        print(RED + f"Error: Movie '{title}' already exists.")
        return

    try:
        year = int(year)
        rating = float(rating)
        if not (MINRATING <= rating <= MAXRATING):
            print(RED + "Error: Rating must be betweeen 1 and 10.")
            return
    except ValueError:
        print(RED + "Error: Year und rating must be digits.")
        return

    movies[title] = {"year": year, "rating": rating}
    save_movies(movies)
    print(RED + f"Movie '{title}' added successfully!")


def delete_movie(title):
    """
    Deletes a movie from the movies database.
    Loads the information from the JSON file, deletes the movie,
    and saves it. The function doesn't need to validate the input.
    """

    movies = get_movies()
    if title in movies:
        del movies[title]
        save_movies(movies)
        print(RED + f"Movie '{title}' successfully deleted." + BLUE)
    else:
        print(RED + f"Error: Movie '{title}' is not in the Json file." + BLUE)


def update_movie(title, rating):
    """
    Updates a movie from the movies database.
    Loads the information from the JSON file, updates the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movies = get_movies()
    if title not in movies:
        print(RED + f"Error: Movie '{title}' is not in the Json file.")
        return

    try:
        rating = float(rating)
        if not (MINRATING <= rating <= MAXRATING):
            print(RED + "Error: Rating have to be between 1 and 10.")
            return
    except ValueError:
        print(RED + "Error: Rating have to be a valid digit.")
        return

    movies[title]["rating"] = rating
    save_movies(movies)
    print(RED + f"Rating for '{title}' is updated to {rating}.")

