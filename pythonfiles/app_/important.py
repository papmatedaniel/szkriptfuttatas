import json
# Importáljuk a get_resource_path függvényt a segédfájlunkból
from .resource_util import get_resource_path


# Provided weapon data
# Helyes útvonal meghatározása az EXE-hez is
weapon_path = get_resource_path('jsonfiles/weapons_data.json')
with open(weapon_path, 'r') as file:
    weapons_data = json.load(file)


# Provided character data
# Helyes útvonal meghatározása az EXE-hez is
character_path = get_resource_path('jsonfiles/characters_data.json')
with open(character_path, 'r') as file:
    characters_data = json.load(file)


# Provided teleport data
# Helyes útvonal meghatározása az EXE-hez is
teleport_path = get_resource_path('jsonfiles/teleport_data.json')
with open(teleport_path, 'r') as file:
    teleport_data = json.load(file)


# Provided sercret_setting data
# Helyes útvonal meghatározása az EXE-hez is
sercret_settings_path = get_resource_path('jsonfiles/secret_settings_data.json')
with open(sercret_settings_path, 'r') as file:
    secret_settings_data = json.load(file)


# Provided sercret_setting data
# Helyes útvonal meghatározása az EXE-hez is
weapon_morphing_data = get_resource_path('jsonfiles/weapon_morphing_data.json')
with open(weapon_morphing_data, 'r') as file:
    weapon_morphing_data = json.load(file)