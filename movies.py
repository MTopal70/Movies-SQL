import movie_storage_sql as storage
import statistics
import random
import matplotlib.pyplot as plt
import filter_movies
import movie_fetcher

RED = "\033[91m"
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
    print("8. Movies sorted by rating/year")
    print("9. Generate website")
    print("10. Filter movies by rating/year")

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
    movies = storage.list_movies()
    if not movies:
        print(RED + "No movies found.")
    else:
        for title, data in movies.items():
            print(f"{title}, rating: {data['rating']}, year: {data['year']}")
    print(f"\n{len(movies)} movies in Database")

def add_new_movie():
    title = input("Enter movie title: ").strip()
    data = movie_fetcher.fetch_movie_data(title)
    if not data:
        print(RED + "Could not fetch movie data.")
        return

    print(f"\nFetched from OMDb:")
    print(f"Title: {data['title']}")
    print(f"Year: {data['year']}")
    print(f"Rating: {data['rating']}")
    print(f"Poster URL: {data['poster_url']}")

    confirm = input("Add this movie to database? (y/n): ").lower()
    if confirm == "y":
        storage.add_movie(data["title"], data["year"], data["rating"], data["poster_url"])

def delete_movie():
    title = input("Enter movie title to delete: ").strip()
    if not title:
        print(RED + "Movie title cannot be empty.")
        return
    storage.delete_movie(title)

def update_movie_rating():
    title = input("Enter movie title to update: ").strip()
    if not title:
        print(RED + "Movie title cannot be empty.")
        return
    try:
        rating = float(input("Enter new rating (1–10): "))
        if MINRATING <= rating <= MAXRATING:
            storage.update_movie(title, rating)
        else:
            print(RED + "Rating must be between 1 and 10.")
    except ValueError:
        print(RED + "Rating must be a valid number.")

def statistic():
    movies = storage.list_movies()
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
    movies = storage.list_movies()
    if not movies:
        print(RED + "No movies found.")
        return
    title, data = random.choice(list(movies.items()))
    print(f"Random movie: {title}, rating {data['rating']}")

def search_movies():
    movies = storage.list_movies()
    query = input("Enter movie name or part of title: ").strip().lower()
    results = {t: d for t, d in movies.items() if query in t.lower()}
    if results:
        print("\n--- Found Movies ---")
        for title, data in results.items():
            print(f"{title}, rating: {data['rating']}, year: {data['year']}")
    else:
        print(RED + "No matching movies found.")

def sorted_movies():
    movies = storage.list_movies()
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
    movies = storage.list_movies()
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

def main():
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
            generate_website.generate_index_page()
        elif choice == 10:
            filter_movies.filter_movies()
        elif choice == 0:
            print("Bye!")
            break

if __name__ == "__main__":
    main()
