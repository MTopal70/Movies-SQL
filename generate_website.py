from movie_storage_sql import list_movies, list_movies_by_user

"""
Website Generator Module for Movie Collections.

This module creates personalized HTML pages for each user's movie library.
It uses a predefined HTML template and dynamically inserts movie data into a responsive grid layout.

Features:
- Generates HTML blocks for each movie including poster, title, year, and rating
- Embeds movie data into a template using placeholder replacement
- Creates a separate webpage for each user with a customized title
- Supports integration with IMDb links (via poster click, if implemented)
- Designed to scale for large collections using CSS grid layout

Usage:
Call `generate_index_page(user_id, username)` to create a webpage for the given user.
Requires a valid HTML template file located at `_static/index_template.html`.
Generated pages are saved as `_static/{username}.html`.

Dependencies:
- movie_storage_sql (for accessing user-specific movie data)
"""



def generate_movie_grid_html(user_id: int) -> str:
    """Generates HTML blocks for each movie."""
    movies = list_movies_by_user(user_id)
    html_blocks = []
    for title, data in movies.items():
        poster = data.get("poster_url", "")
        year = data.get("year", "")
        rating = data.get("rating", "")
        block = f"""
       <li>
         <div class="movie">
           <img class="movie-poster" src="{poster}" alt="Poster for {title}"/>
           <div class="movie-title">{title}</div>
            <div class="movie-year">{year}</div>
            <div class="movie-rating">Rating: {rating}</div>
          </div>
        </li>
        """
        html_blocks.append(block.strip())
    return "\n".join(html_blocks)


def generate_index_page(user_id, username):
    """Generates index.html from template and movie data."""
    try:
        with open("_static/index_template.html", "r", encoding="utf-8") as file:
            template = file.read()
    except FileNotFoundError:
        print("Template file not found.")
        return

    movie_grid_html = generate_movie_grid_html(user_id)
    final_html = template.replace("__TEMPLATE_TITLE__", f"{username}'s Movie Collection")
    final_html = final_html.replace("__TEMPLATE_MOVIE_GRID__", movie_grid_html)

    with open(f"_static/{username}.html", "w", encoding="utf-8") as file:
        file.write(final_html)

    print("Website was generated successfully.")
