import random

world_cup_2026_teams = [
    "Algeria",
    "Argentina",
    "Australia",
    "Austria",
    "Belgium",
    "Bosnia and Herzegovina",
    "Brazil",
    "Cape Verde",
    "Canada",
    "Colombia",
    "DR Congo",
    "Ivory Coast",
    "Croatia",
    "Curaçao",
    "Czechia",
    "Ecuador",
    "Egypt",
    "England",
    "France",
    "Germany",
    "Ghana",
    "Haiti",
    "Iran",
    "Iraq",
    "Japan",
    "Jordan",
    "Mexico",
    "Morocco",
    "Netherlands",
    "New Zealand",
    "Norway",
    "Panama",
    "Paraguay",
    "Portugal",
    "Qatar",
    "Saudi Arabia",
    "Scotland",
    "Senegal",
    "South Africa",
    "South Korea",
    "Spain",
    "Sweden",
    "Switzerland",
    "Tunisia",
    "Turkey",
    "United States",
    "Uruguay",
    "Uzbekistan",
    "JOKER 1",
    "JOKER 2"
]

jolly_boys = [
    "Andy",
    "Chris",
    "Dan",
    "James",
    "Martin",
    "Rich",
    "Steve",
    "Stu G",
    "Stu T",
    "Toby"
]

random.shuffle(world_cup_2026_teams)

for jb in jolly_boys:
    teams = []
    i = 0
    while i < 5:
        team = random.choice(world_cup_2026_teams)
        teams.append(team)
        world_cup_2026_teams.remove(team)
        i += 1
    print(jb, teams)
        