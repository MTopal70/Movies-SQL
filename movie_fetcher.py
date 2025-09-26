import requests
import os
from dotenv import load_dotenv

"""
Movie Fetcher Module using OMDb REST API.

This module provides functionality to retrieve movie metadata from the OMDb API based on a given title.
It is used to enrich the local movie database with external data such as release year, IMDb rating, and poster image.

Features:
- Connects to the OMDb REST API via HTTP GET requests
- Parses JSON responses and extracts relevant movie fields
- Handles network errors and missing movie data gracefully
- Loads API key securely from environment variables using python-dotenv

Returned Data:
- title: Movie title (str)
- year: Release year (int)
- rating: IMDb rating (float)
- poster_url: URL to the movie poster (str)

Usage:
Call `fetch_movie_data(title)` with a movie title to retrieve metadata.
Requires a valid OMDb API key stored in a `.env` file as OMDB_API_KEY.

Dependencies:
- requests
- python-dotenv
"""

load_dotenv()
API_KEY = os.getenv("OMDB_API_KEY")

OMDB_URL = "http://www.omdbapi.com/"
#OMDB_URL = "http://www.omdbapi.com/?i=tt3896198&apikey=fe0fb4c2/"


def fetch_movie_data(title: str) -> dict:
    """Fetch movie data from OMDb API by title."""
    params = {"t": title, "apikey": API_KEY}
    try:
        response = requests.get(OMDB_URL, params=params, timeout=10)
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


