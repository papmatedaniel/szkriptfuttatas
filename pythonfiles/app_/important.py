import json

# Provided weapon data
with open('jsonfiles/weapons_data.json', 'r') as file:
    weapons_data = json.load(file)


# Provided character data
with open('jsonfiles/characters_data.json', 'r') as file:
    characters_data = json.load(file)


# Provided teleport data
with open('jsonfiles/teleport_data.json', 'r') as file:
    teleport_data = json.load(file)

