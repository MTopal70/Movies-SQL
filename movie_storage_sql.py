from sqlalchemy import create_engine, text

"""
Movie Storage Module using SQLite and SQLAlchemy.

This module handles persistent storage and retrieval of movie data for a multi-user movie collection app.
It uses SQLAlchemy to interact with a SQLite database and provides functions for managing users and their movies.

Features:
- Initializes database with two tables: users and movies
- Supports CRUD operations for movies:
- Add, update, delete, list movies per user
- Ensures user-specific movie isolation via foreign key relationships
- Fetches and stores metadata including title, year, rating, and poster URL
- Provides utility functions for user creation, lookup, and movie existence checks

Usage:
This module is imported by the main application and automatically initializes the database on load.
All functions are designed to work with user-specific data, enabling multi-user support.

Tables:
- users(id INTEGER, name TEXT)
- movies(id INTEGER, title TEXT, year INTEGER, rating REAL, poster_url TEXT, user_id INTEGER)

External Dependencies:
- SQLAlchemy (for database connectivity and execution)
"""

# Define the database URL
DB_URL = "sqlite:///movies.db"

# Create the engine
engine = create_engine(DB_URL, echo=True)

# Create the movies table if it does not exist
def initialize_database():
    with engine.connect() as connection:
#        connection.execute(text("""
#            DROP TABLE IF EXISTS movies;
#        """))  # optional: nur wenn du alte Struktur löschen willst
#        connection.execute(text("""
#            DROP TABLE IF EXISTS users;
#       """))  # optional: nur wenn du alte Struktur löschen willst

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            );

        """))

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                year INTEGER NOT NULL,
                rating REAL NOT NULL,
                poster_url TEXT,
                user_id INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );
        """))

        connection.commit()


def list_movies(user_id: int) -> dict:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating, poster_url FROM movies"
                                         "Where user_id = :user_id"), {"user_id": user_id})
        return {
            row[0]: {
                "year": row[1],
                "rating": row[2],
                "poster_url": row[3]
            } for row in result
        }

def add_movie(title: str, year: int, rating: float, poster_url: str, user_id: int) -> None:
    with engine.begin() as connection:
        try:
            connection.execute(text("""
                INSERT INTO movies (title, year, rating, poster_url, user_id)
                VALUES (:title, :year, :rating, :poster_url, :user_id)
            """), {
                "title": title,
                "year": year,
                "rating": rating,
                "poster_url": poster_url,
                "user_id": user_id
            })
            #connection.commit()
            print(f"Movie '{title}' added successfully.")
        except Exception as e:
            print(f"Error adding movie: {e}")


def delete_movie(title: str, user_id) -> None:
    """Delete a movie from the database."""
    with engine.begin() as connection:
        result = connection.execute(text("DELETE FROM movies WHERE title = :title AND user_id = :user_id"),
                                    {"title": title, "user_id": user_id})
        return result.rowcount > 0

def update_movie(title: str, rating: float, user_id) -> None:
    """Update a movie's rating in the database."""
    with engine.begin() as connection:
        result = connection.execute(text("""
            UPDATE movies SET rating = :rating WHERE title = :title AND user_id = :user_id
        """), {"title": title, "rating": rating, "user_id": user_id})
        #connection.commit()
        if result.rowcount:
            print(f"Movie '{title}' updated successfully.")
        else:
            print(f"Movie '{title}' not found.")

def movie_exists_for_user(title: str, user_id: int) -> bool:
    with engine.begin() as conn:
        result = conn.execute(text("""
            SELECT COUNT(*) FROM movies WHERE title = :title AND user_id = :user_id
        """), {"title": title, "user_id": user_id})
        return result.scalar() > 0


def create_user(name: str) -> int:
    try:
        with engine.begin() as conn:
            conn.execute(text("INSERT INTO users (name) VALUES (:name)"), {"name": name})
    except Exception as e:
        print(f"User creation failed: {e}")

    with engine.begin() as conn:
        result = conn.execute(text("SELECT id FROM users WHERE name = :name"), {"name": name})
        return result.scalar()

def get_all_users() -> list:
    with engine.begin() as conn:
        result = conn.execute(text("SELECT name FROM users"))
        return [row[0] for row in result]

def get_user_id(name: str) -> int:
    with engine.begin() as conn:
        result = conn.execute(text("SELECT id FROM users WHERE name = :name"), {"name": name})
        return result.scalar()

def list_movies_by_user(user_id: int) -> dict:
    with engine.begin() as conn:
        result = conn.execute(text("""
            SELECT title, year, rating, poster_url FROM movies WHERE user_id = :uid
        """), {"uid": user_id})
        return {
            row[0]: {
                "year": row[1],
                "rating": row[2],
                "poster_url": row[3]
            } for row in result
        }

initialize_database()