from movie_storage_sql import list_movies

def generate_movie_grid_html() -> str:
    """Generates HTML blocks for each movie."""
    movies = list_movies()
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

def generate_index_page():
    """Generates index.html from template and movie data."""
    try:
        with open("_static/index_template.html", "r", encoding="utf-8") as file:
            template = file.read()
    except FileNotFoundError:
        print("Template file not found.")
        return

    movie_grid_html = generate_movie_grid_html()
    final_html = template.replace("__TEMPLATE_TITLE__", "My Movie Collection")
    final_html = final_html.replace("__TEMPLATE_MOVIE_GRID__", movie_grid_html)

    with open("_static/index.html", "w", encoding="utf-8") as file:
        file.write(final_html)

    print("Website was generated successfully.")
