import os
import sys

def get_resource_path(relative_path):
    """
    Meghatározza az abszolút útvonalat az erőforrásokhoz (pl. JSON),
    függetlenül attól, hogy a program fut-e Python szkriptként vagy 
    PyInstaller által generált EXE-ként.
    """
    try:
        # Ha PyInstaller által fagyasztva van, a sys._MEIPASS az ideiglenes mappa útvonala.
        base_path = sys._MEIPASS
    except Exception:
        # Ha sima Python szkriptként fut (fejlesztés alatt).
        # A szkriptfuttatas/ mappa gyökere lesz az alap.
        # Feltételezzük, hogy ez a segédfájl a pythonfiles/app_/ alatt van.
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

    # Összefűzzük az alap útvonalat a JSON/erőforrás fájl relatív útvonalával.
    return os.path.join(base_path, relative_path)

if __name__ == '__main__':
    # Példa használat (futtatáskor nem szükséges)
    # A jsonfiles/characters_data.json elérési útját adja vissza
    print(get_resource_path("jsonfiles/characters_data.json"))
