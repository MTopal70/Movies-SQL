import requests

API_KEY = "fe0fb4c2"  # später über .env laden
OMDB_URL = "http://www.omdbapi.com/"
#OMDB_URL = "http://www.omdbapi.com/?i=tt3896198&apikey=fe0fb4c2/"


def fetch_movie_data(title: str) -> dict:
    """Fetch movie data from OMDb API by title."""
    params = {"t": title, "apikey": API_KEY}
    try:
        response = requests.get(OMDB_URL, params=params, timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return {}

    data = response.json()
    if data.get("Response") == "False":
        print(f"Movie not found: {data.get('Error')}")
        return {}

    return {
        "title": data.get("Title"),
        "year": int(data.get("Year", 0)),
        "rating": float(data.get("imdbRating", 0)),
        "poster_url": data.get("Poster")
    }


