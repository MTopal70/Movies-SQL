"""
This program stores movies with his rates and years in Json file.
It has CRUD functionalities (C= create, R = Read, U = update, D = delete)
A menu is offered to the user to add new movies, delete movies
and for example search for movies.
Also an extended search functionality is implemented.
"""

import statistics
import random
import matplotlib.pyplot as plt
import movie_storage
import filter_movies

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAXRATING = 10
MINRATING = 1


def display_menu():
    print(BLUE + "\n********** My Movies Database **********")
    print("Menu:")
    print("0. Exit")
    print("1. List movies")
    print("2. Add movie")
    print("3. Delete movie")
    print("4. Update movie")
    print("5. Stats")
    print("6. Random movie")
    print("7. Search movie")
    print("8. Movies sorted by rating")
    print("9. Create Rating Histogram")
    print("10. Filter movies by rating/year")


def get_choice():
    """
    gets the choice the user made
    expects a value between 1 and 10
    """
    while True:  # expects a value between 1 and 10
        try:
            choice = int(input("Enter choice (0-10): "))
            if 0 <= choice <= 10:
                return choice
            else:
                print(RED + "Invalid choice! Please enter a number between 0 and 10.")
        except ValueError:
            print(RED + "Invalid input! Please enter a number.")


def list_the_movies():
    """
    Prints out all the movies with their ratings and release years from the database.
    Calls the get_movies function to retrieve the data.
    """
    movies = movie_storage.get_movies()
    if not movies:
        print(RED + "No movies found in Database.")
    else:
        for title, details in movies.items():
            print(f"{title}, rating: {details['rating']}, year: {details['year']}")
    print(f"\n{len(movies)} movies in Database")


def add_new_movie() -> None:
    """
    # this function adds a new movie and the rating into to the databse
    # Get the data from the JSON file
    """
    while True:
        title = input("Enter movie title: ").strip()
        if not title:
            print(RED + "Movie title cannot be empty.")
            continue

        try:
            year = int(input("Enter year of release: "))
            rating = float(input("Enter rating (1-10): "))
            if MINRATING <= rating <= MAXRATING:
                break
            else:
                print(RED + "Rating must be between 1 and 10.")
        except ValueError:
            print(RED + "Year and rating must be valid numbers.")
            continue

    movie_storage.add_movie(title, year, rating)


def delete_movie():
    """
    Wrapper function to delete a movie.
    Calls the optimized delete_movie function.
    """
    while True:
        title = input("Enter movie title to delete: ").strip()
        if not title:
            print(RED + "Movie title cannot be empty.")
            continue

        movie_storage.delete_movie(title)
        break


def update_movie_rating():
    """
    Updates the rating for a movie.
    calls the optimized update_movie function.
    """
    while True:
        title = input("Enter movie title to update: ").strip()
        if not title:
            print(RED + "Movie title cannot be empty.")
            continue

        try:
            rating = float(input("Enter new rating (1-10): "))
            if MINRATING <= rating <= MAXRATING:
                break
            else:
                print(RED + "Rating must be between 1 and 10.")
        except ValueError:
            print(RED + "Rating must be a valid number.")
            continue

    movie_storage.update_movie(title, rating)


def statistic():
    """
    Calculates and displays rating statistics for the movie database.
    Shows all movies that tie for best and worst rating.
    """
    movies = movie_storage.get_movies()
    if not movies:
        print(RED + "No movies found in the database.")
        return

    ratings = [details["rating"] for details in movies.values()]
    avg_rating = sum(ratings) / len(ratings)
    median_rating = statistics.median(ratings)

    highest_rating = max(ratings)
    lowest_rating = min(ratings)

    best_movies = [title for title, details in movies.items() if details["rating"] == highest_rating]
    worst_movies = [title for title, details in movies.items() if details["rating"] == lowest_rating]

    print("\n--- Movie Statistics ---")
    print(f"Average rating: {avg_rating:.2f}")
    print(f"Median rating: {median_rating:.2f}")
    print(f"Best rated movie(s):")
    for movie in best_movies:
        print(f"  - {movie}, rating {movies[movie]['rating']}")
    print(f"Worst rated movie(s):")
    for movie in worst_movies:
        print(f"  - {movie}, rating {movies[movie]['rating']}")


def printout_random_movie():
    """
    This function printsout a random movie with his details
    """

    movies = movie_storage.get_movies()
    if not movies:
        print(RED + "No movies found in the database.")
        return

    title, details = random.choice(list(movies.items()))
    print(f"Random movie: {title}, rating {details['rating']}")


def search_movies():
    """
    This function searches for the entered movie
    Partial names accepted
    """

    movies = movie_storage.get_movies()
    search_query = input("Enter movie name or part of a title: ").strip().lower()

    matched_movies = {title: details for title, details in movies.items() if search_query in title.lower()}

    if matched_movies:
        print("\n--- Found Movies ---")
        for title, details in matched_movies.items():
            print(f"{title}, rating: {details['rating']}, year: {details['year']}")
    else:
        print(RED + "No matching movies found.")


def sorted_movies():
    """
    This function sorts the movies by ratings or years
    """

    movies = movie_storage.get_movies()
    if not movies:
        print(RED + "No movies found in the database.")
        return

    print("\nHow would you like to sort the movies?")
    print("1. By rating (highest first)")
    print("2. By year (latest first)")
    print("3. By year (oldest first)")

    while True:
        choice = input("Choose sorting option (1-3): ").strip()
        if choice in ("1", "2", "3"):
            break
        else:
            print(RED + "Invalid option. Please enter 1, 2 or 3.")

    if choice == "1":
        sorted_list = sorted(movies.items(), key=lambda item: item[1]['rating'], reverse=True)
        print("\n--- Movies Sorted by Rating ---")
    elif choice == "2":
        sorted_list = sorted(movies.items(), key=lambda item: item[1]['year'], reverse=True)
        print("\n--- Movies Sorted by Year (Newest First) ---")
    else:
        sorted_list = sorted(movies.items(), key=lambda item: item[1]['year'])
        print("\n--- Movies Sorted by Year (Oldest First) ---")

    for title, details in sorted_list:
        print(f"{title}, year: {details['year']}, rating: {details['rating']}")


def create_and_save_rating_histogram():
    """
    This function creates a histogram and saves it in file
    """

    movies = movie_storage.get_movies()
    if not movies:
        print(RED + "No movies found in the database.")
        return

    file_name = input("Enter filename for histogram (e.g., histogram.png): ").strip()
    ratings = [details["rating"] for details in movies.values()]

    plt.hist(ratings, bins=range(1, 12), edgecolor="black", alpha=0.7)
    plt.xlabel("Rating")
    plt.ylabel("Number of Movies")
    plt.title("Movie Rating Histogram")

    plt.savefig(file_name)
    print(f"Histogram saved as {file_name}")


def main():
    """
    main creates the movie Database (dictionary)
    Dictionary to store the movies and the rating
    """

    while True:  # while loop to repeat the choice endless.. opt out my exit part cause not asked ..
        display_menu()
        choice = get_choice()

        if choice == 1:
            print("Listing movies...")
            list_the_movies()
        elif choice == 2:
            print("Adding a movie...")
            add_new_movie()
        elif choice == 3:
            print("Deleting a movie...")
            delete_movie()
        elif choice == 4:
            print("Updating a movie...")
            update_movie_rating()
        elif choice == 5:
            print("Showing statistics...")
            statistic()
        elif choice == 6:
            print("Selecting a random movie...")
            printout_random_movie()
        elif choice == 7:
            print("Searching for a movie...")
            search_movies()
        elif choice == 8:
            print("Sorting movies by rating...")
            sorted_movies()
        elif choice == 9:
            print("Create and save rating histogram...")
            create_and_save_rating_histogram()
        elif choice == 10:
            print("10. Filter movies by rating/year")
            filter_movies.filter_movies()
        elif choice == 0:
            print("Bye!")
            break


if __name__ == "__main__":
    main()