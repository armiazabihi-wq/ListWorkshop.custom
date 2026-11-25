def showList(aList) :
    print(aList)

def show_games(games):
    print("--- Mina spel ---")
    for game in games:
        print("-", game)
    print("Total antal spel:", len(games))

def show_temperatures(temperatures, mean_temp):
    print("--- temperaturanalys ---")
    print("Antal mätningar:", len(temperatures))
    print("Högsta temperatur:", max(temperatures))
    print("Lägsta temperature:", min(temperatures))
    print("Medeltemperature:", round(mean_temp, 1))
    print("Temeperaturer över medel:")
    for temp in temperatures:
        if temp > mean_temp:
            print(temp, "grader")