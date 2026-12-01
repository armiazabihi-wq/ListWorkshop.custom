import random


def get_temperature():
    temperature = [12, 15, 20, 27, 10, 7, 8]
    return temperature


def get_games():
    games = ["Minecraft", "GTA", "Roblox", "Fortnite", "Red Dead"]
    return games


def get_shopping_list():
    shopping_list = ["Eggs", "Milk", "Chocolate bread"]
    shopping_list.append("Cereal")
    shopping_list.append("Cheese")
    shopping_list.insert(1, "Butter")
    shopping_list.remove("Cheese")
    shopping_list.pop(2)
    return shopping_list


def get_scores():
    scores = [12, 17, 5, 80, 10, 7, 92, 8]
    return scores


def collect_scores():
    scores = []
    for i in range (5):
        score = int(input("Ange ett spel resultat"))
        scores.append(score)
    return scores


def get_names():
    names = ["Adam", "Armia", "Rayan", "Ibrahim", "Madeeo", "Sam", "Emin", "Lucas"]
    return names


def get_cities():
    cities = ["Gothenburg", "Malmö", "Stockholm", "Uppsala", "Västerås", "Örebro"]
    return cities


def get_food():
    food = ["Fries", "Pizza", "Burger", "Hotdog", "Salad", "Cereal"]
    return food


def get_drinks():
    drinks = ["Water", "Soda", "Milk", "Juice", "Coffee", "Tea"]
    return drinks


def get_countries():
    countries = ["Sweden", "Finland", "Norway", "Denmark", "Iceland", "Germany"]
    return countries

def get_events():
    return [
        "Det sker ett storm",
        "Det börjar snöa",
        "Du hittar en 100 lap!",
        "Du ramlade ner för trapporna",
        "Pele bakade paj för dig"
    ]

def roll_dice():
    rolls = []
    for i in range(100):
        rolls.append(random.randint(1, 6))
    return rolls

def get_spelare():
    players = []
    for i in range(5):
        name = input(f"Ge ett namn för spelare {i + 1}: ")
        players.append(name)
    random.shuffle(players)
    return players
