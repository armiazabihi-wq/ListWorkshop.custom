import data
import show
import calculateData as cd
import random

resultat = cd.getMean(data.get_temperature())

mina_movies = ["John Wick", "Spiderman", "Back To The Fututr", "Deadpool", "Interstellar"]
print("Mina movie:", mina_movies)
print("Antal movie:", len(mina_movies))
print("Första:", mina_movies[0])
print("Tredje:", mina_movies[2])
print("Sista:", mina_movies[-1])

mina_movies[1] = "Deadpool"
print("uppdaterad movielist:", mina_movies)

scores = data.get_scores()
print("--- Spelscore ---")
for score in scores:
    print("Score:", score, "Dubbelt:", score * 2)

shopping_list = data.get_shopping_list()
print("Shopping List:", shopping_list)

games = data.get_shopping_list()
show.show_games(games)

print("Score högre än 50:")
for score in scores:
    if score > 50:
        print(score)


temperatures = data.get_temperature()
mean_temp = cd.getMean(temperatures)
show.show_temperatures(temperatures, mean_temp)


user_score = data.collect_scores()
print("Din spelscore:", user_score)
print("Högst spelscore:", max(user_score))
print("Lägst spelscore:", min(user_score))
print("Medelvärde:", cd.getMean(user_score))


print("Namn:", data.get_names(), "Antal:", len(data.get_names()))
print("Mat:", data.get_food(), "Antal:", len(data.get_food()))
print("Dryck:", data.get_drinks(), "Antal:", len(data.get_drinks()))
print("Countries:", data.get_countries(), "Antal:", len(data.get_countries()))
print("Food:", data.get_food(), "Antal:", len(data.get_food()))
print("Games:", data.get_games(), "Antal:", len(data.get_games()))
print("Cities:", data.get_cities(), "Antal:", len(data.get_cities()))


print("Slumpmässiga händelser (F1) ")
events = data.get_events()
for i in range(3):
    print("Händelse", i + 1 ":", random.choice(events))

print("Dice kast 100 st (F3)")
dice_rolls = data.roll_dice()
for side in range(1, 7):
    print("Antal", side, ":", dice_rolls.count(side))
print("medelvärde dice kast:", round(cd.getMean(dice_rolls), 2))

print("Random turordning (F4)")
players = data.get_spelare()
for i, player in enumerate(players, start=1):
    print(f"Spelare {i}: {player}")