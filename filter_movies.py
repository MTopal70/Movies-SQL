import movie_storage

def filter_movies() ->None:
  """
  This function filters movies
  On specific criteria(min. rating, start year and year)
  Empty inputs are allowed
  """
  movies = movie_storage.get_movies()
  if not movies:
    print("No movie in Database.")
    return

  min_rating_input = input("Enter minimum rating (leave blank for no minimum rating): ").strip()
  start_year_input = input("Enter start year (leave blank for no start year): ").strip()
  end_year_input = input("Enter end year (leave blank for no end year): ").strip()

  try:
    min_rating = float(min_rating_input) if min_rating_input else None
  except ValueError:
    print("Rating must be an Integer between 0 an 10.")
    return

  try:
    start_year = int(start_year_input) if start_year_input else None
  except ValueError:
    print("Start year must be an Integer in YYYY.")
    return

  try:
    end_year = int(end_year_input) if end_year_input else None
  except ValueError:
    print("End year must be an Integer in YYYY.")
    return

  filtered = []
  for title, details in movies.items():
    rating = details["rating"]
    year = details["year"]

    if min_rating is not None and rating < min_rating:
      continue
    if start_year is not None and year < start_year:
      continue
    if end_year is not None and year > end_year:
      continue

    filtered.append((title, year, rating))

  if filtered:
    print("\nFiltered Movies:")
    for title, year, rating in sorted(filtered, key=lambda x: (-rating, x[1])):
      print(f"{title} ({year}): {rating}")
  else:
    print("No movies by your filter criteria.")
