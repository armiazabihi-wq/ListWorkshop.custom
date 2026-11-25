my_movies = ["John Wick", "Spiderman", "Back To The Future", "Deadpool", "Interstellar"]
print("Mina movies:", my_movies)
print("Antal movies:", len(my_movies))

print("Första:", my_movies[0])
print("Tredje:", my_movies[2])
print("Sista:", my_movies[-1])

my_movies[1] = "Deadpool"
print("uppdatera filmlist:", my_movies)

games = data.get_games()
show.show_games(games)

shopping_list = data.get_shopping_list()
print("Inköplist:", shopping_list)