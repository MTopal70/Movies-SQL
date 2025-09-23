from sqlalchemy import create_engine, text

"""
Creates the new Database for the movies
"""
# Define the database URL
DB_URL = "sqlite:///movies.db"

# Create the engine
engine = create_engine(DB_URL, echo=True)

# Create the movies table if it does not exist
def initialize_database():
    with engine.connect() as connection:
        connection.execute(text("""
            DROP TABLE IF EXISTS movies;
        """))  # optional: nur wenn du alte Struktur löschen willst

        connection.execute(text("""
            CREATE TABLE movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE NOT NULL,
                year INTEGER NOT NULL,
                rating REAL NOT NULL,
                poster_url TEXT
            )
        """))
        connection.commit()


def list_movies() -> dict:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating, poster_url FROM movies"))
        return {
            row[0]: {
                "year": row[1],
                "rating": row[2],
                "poster_url": row[3]
            } for row in result
        }

def add_movie(title: str, year: int, rating: float, poster_url: str = "") -> None:
    with engine.connect() as connection:
        try:
            connection.execute(text("""
                INSERT INTO movies (title, year, rating, poster_url)
                VALUES (:title, :year, :rating, :poster_url)
            """), {
                "title": title,
                "year": year,
                "rating": rating,
                "poster_url": poster_url
            })
            connection.commit()
            print(f"Movie '{title}' added successfully.")
        except Exception as e:
            print(f"Error adding movie: {e}")


def delete_movie(title: str) -> None:
    """Delete a movie from the database."""
    with engine.connect() as connection:
        result = connection.execute(text("DELETE FROM movies WHERE title = :title"), {"title": title})
        connection.commit()
        if result.rowcount:
            print(f"Movie '{title}' deleted successfully.")
        else:
            print(f"Movie '{title}' not found.")

def update_movie(title: str, rating: float) -> None:
    """Update a movie's rating in the database."""
    with engine.connect() as connection:
        result = connection.execute(text("""
            UPDATE movies SET rating = :rating WHERE title = :title
        """), {"title": title, "rating": rating})
        connection.commit()
        if result.rowcount:
            print(f"Movie '{title}' updated successfully.")
        else:
            print(f"Movie '{title}' not found.")

initialize_database()