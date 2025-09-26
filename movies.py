import movie_storage_sql as storage
import statistics
import random
import matplotlib.pyplot as plt
import movie_fetcher

"""
Movie Management Application with Database Support.

This program provides a command-line interface for managing personal movie collections.
It supports full CRUD operations (Create, Read, Update, Delete), statistical analysis,
and random selection of movies. Movie data is fetched dynamically from the OMDb REST API.

Features:
- Multi-user support: each user maintains a separate movie library
- Persistent storage using SQLite
- Automatic poster and metadata retrieval via OMDb API
- Statistics: average, median, best/worst rated movies
- Website generation for each user's collection
- Responsive menu-driven interface

Usage:
Upon launch, users can select or create a profile. All actions are performed via a numbered menu.
"""


RED = "\033[91m"
BLUE = "\033[94m"
GREEN = "\033[92m"
MAXRATING = 10
MINRATING = 1
active_user = None  # stores (id, name)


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
    print("8. Movies sorted by rating/year")
    print("9. Generate website")
    print("10. Switch user")

def get_choice():
    while True:
        try:
            choice = int(input("Enter choice (0–10): "))
            if 0 <= choice <= 10:
                return choice
            else:
                print(RED + "Invalid choice! Please enter a number between 0 and 10.")
        except ValueError:
            print(RED + "Invalid input! Please enter a number.")

def list_movies():
    movies = storage.list_movies_by_user(active_user[0])
    if not movies:
        print(RED + "No movies found.")
    else:
        for title, data in movies.items():
            print(f"{title}, rating: {data['rating']}, year: {data['year']}")
    print(f"\n{len(movies)} movies in Database")

def add_new_movie():
    title = input("Enter movie title: ").strip()
    data = movie_fetcher.fetch_movie_data(title)
    print(BLUE + "Bin in add_new_movie")
    if not data:
        print(RED + "Could not fetch movie data.")
        return

    # check if the movie is alreaday in database for this user
    print(BLUE + "Active User = " + active_user[1])
    if storage.movie_exists_for_user(data["title"], active_user[0]):
        print(RED + f"'{data['title']}' is already in your collection.")
        return

    print(f"\nFetched from OMDb:")
    print(f"Title: {data['title']}")
    print(f"Year: {data['year']}")
    print(f"Rating: {data['rating']}")
    print(f"Poster URL: {data['poster_url']}")

    confirm = input("Add this movie to database? (y/n): ").lower()
    if confirm == "y":
        storage.add_movie(data["title"], data["year"], data["rating"], data["poster_url"], active_user[0])


def delete_movie():
    title = input("Enter movie title to delete: ").strip()
    if not title:
        print(RED + "Movie title cannot be empty.")
        return
    success = storage.delete_movie(title,active_user[0])
    if success:
        print(GREEN + f"Movie '{title}' was deleted from {active_user[1]}'s collection.")
    else:
        print(RED + f"Movie '{title}' not found in {active_user[1]}'s collection.")


def update_movie_rating():
    title = input("Enter movie title to update: ").strip()
    if not title:
        print(RED + "Movie title cannot be empty.")
        return
    try:
        rating = float(input("Enter new rating (1–10): "))
        if MINRATING <= rating <= MAXRATING:
            storage.update_movie(title, rating, active_user[0])
        else:
            print(RED + "Rating must be between 1 and 10.")
    except ValueError:
        print(RED + "Rating must be a valid number.")

def statistic():
    movies = storage.list_movies_by_user(active_user[0])
    if not movies:
        print(RED + "No movies found.")
        return
    ratings = [data["rating"] for data in movies.values()]
    avg = statistics.mean(ratings)
    median = statistics.median(ratings)
    best = max(ratings)
    worst = min(ratings)
    best_titles = [t for t, d in movies.items() if d["rating"] == best]
    worst_titles = [t for t, d in movies.items() if d["rating"] == worst]
    print("\n--- Statistics ---")
    print(f"Average rating: {avg:.2f}")
    print(f"Median rating: {median:.2f}")
    print("Best rated movie(s):")
    for title in best_titles:
        print(f"  - {title} ({movies[title]['rating']})")
    print("Worst rated movie(s):")
    for title in worst_titles:
        print(f"  - {title} ({movies[title]['rating']})")

def printout_random_movie():
    movies = storage.list_movies_by_user(active_user[0])
    if not movies:
        print(RED + "No movies found.")
        return
    title, data = random.choice(list(movies.items()))
    print(f"Random movie: {title}, rating {data['rating']}")

def search_movies():
    movies = storage.list_movies_by_user(active_user[0])
    query = input("Enter movie name or part of title: ").strip().lower()
    results = {t: d for t, d in movies.items() if query in t.lower()}
    if results:
        print("\n--- Found Movies ---")
        for title, data in results.items():
            print(f"{title}, rating: {data['rating']}, year: {data['year']}")
    else:
        print(RED + "No matching movies found.")

def sorted_movies():
    movies = storage.list_movies_by_user(active_user[0])
    if not movies:
        print(RED + "No movies found.")
        return
    print("\nSort options:")
    print("1. By rating (highest first)")
    print("2. By year (newest first)")
    print("3. By year (oldest first)")
    while True:
        choice = input("Choose sorting option (1–3): ").strip()
        if choice in ("1", "2", "3"):
            break
        else:
            print(RED + "Invalid option.")
    if choice == "1":
        sorted_list = sorted(movies.items(), key=lambda x: x[1]['rating'], reverse=True)
    elif choice == "2":
        sorted_list = sorted(movies.items(), key=lambda x: x[1]['year'], reverse=True)
    else:
        sorted_list = sorted(movies.items(), key=lambda x: x[1]['year'])
    print("\n--- Sorted Movies ---")
    for title, data in sorted_list:
        print(f"{title}, year: {data['year']}, rating: {data['rating']}")

def create_and_save_rating_histogram():
    movies = storage.list_movies(active_user[0])
    if not movies:
        print(RED + "No movies found.")
        return
    file_name = input("Enter filename for histogram (e.g., histogram.png): ").strip()
    if not file_name.endswith(".png"):
        file_name += ".png"
    ratings = [data["rating"] for data in movies.values()]
    plt.hist(ratings, bins=range(1, 12), edgecolor="black", alpha=0.7)
    plt.xlabel("Rating")
    plt.ylabel("Number of Movies")
    plt.title("Movie Rating Histogram")
    plt.savefig(file_name)
    print(f"Histogram saved as {file_name}")


def select_user():
    users = storage.get_all_users()
    print("Select a user:")
    for i, user in enumerate(users, start=1):
        print(f"{i}. {user}")
    print(f"{len(users)+1}. Create new user")

    while True:
        try:
            choice = int(input("Enter choice: "))
            if 1 <= choice <= len(users):
                name = users[choice - 1]
                user_id = storage.get_user_id(name)
                return (user_id, name)
            elif choice == len(users) + 1:
                name = input("Enter new username: ").strip()
                if not name:
                    print(RED + "Username cannot be empty.")
                    continue
                user_id = storage.create_user(name)
                return (user_id, name)
            else:
                print(RED + f"Please enter a number between 1 and {len(users)+1}.")
        except ValueError:
            print(RED + "Invalid input! Please enter a number.")



def main():
    global active_user
    active_user = select_user()

    while True:
        display_menu()
        choice = get_choice()
        if choice == 1:
            list_movies()
        elif choice == 2:
            add_new_movie()
        elif choice == 3:
            delete_movie()
        elif choice == 4:
            update_movie_rating()
        elif choice == 5:
            statistic()
        elif choice == 6:
            printout_random_movie()
        elif choice == 7:
            search_movies()
        elif choice == 8:
            sorted_movies()
        elif choice == 9:
            import generate_website
            generate_website.generate_index_page(active_user[0], active_user[1])
        elif choice == 10:
            active_user = select_user()
            print(GREEN + f"Switched to user: {active_user[1]}")
        elif choice == 0:
            print("Bye!")
            break

if __name__ == "__main__":
    main()
