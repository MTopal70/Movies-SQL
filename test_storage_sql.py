from movie_storage_sql import add_movie, list_movies, update_movie, delete_movie

# Test: Movie hinzufügen
add_movie("Inception", 2010, 8.8)

# Test: Alle Filme anzeigen
print(list_movies())

# Test: Bewertung aktualisieren
update_movie("Inception", 9.0)
print(list_movies())

# Test: Film löschen
delete_movie("Inception")
print(list_movies())  # Sollte leer sein, wenn nur dieser Film drin war

