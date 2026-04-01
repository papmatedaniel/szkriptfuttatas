import customtkinter
from pythonfiles.app_.generic_root_window import GenericRootWindow
from pythonfiles.weapons.weapon_selection import WeaponsSelectionWindow
from typing import Dict, Any
()
class Fable2RootWindow(GenericRootWindow):
    """
    Egy dedikált ablak a Fable 2 fegyverkategóriák (Melee, Ranged) számára.
    Ezt az ablakot a fő WeaponsRootWindow nyitja meg.
    """
    def __init__(self,
                 master_window,
                 category_name: str,
                 category_data: Dict[str, Any],
                 global_fable2_melee_weapon: customtkinter.StringVar,
                 global_fable2_ranged_weapon: customtkinter.StringVar,
                 global_fable3_all_weapon_status: customtkinter.StringVar):
        
        # A globális változókat tovább kell adnunk, hogy a végső ablak is elérje őket
        self.global_fable2_melee_weapon = global_fable2_melee_weapon
        self.global_fable2_ranged_weapon = global_fable2_ranged_weapon
        self.global_fable3_all_weapon_status = global_fable3_all_weapon_status

        # Ez az ablak-leképezés már a konkrét fegyverválasztó ablakra mutat
        window_map = {
            sub_category: {
                'class': WeaponsSelectionWindow,
                'constructor_args': [
                    'self',
                    'category_name',  # Ez lesz "Melee" vagy "Ranged"
                    'category_data',  # A konkrét fegyverek adatai
                    'global_fable2_melee_weapon',
                    'global_fable2_ranged_weapon',
                    'global_fable3_all_weapon_status'
                ],
                'sync_radio': True
            } for sub_category in category_data.keys()
        }

        # A GenericRootWindow szülő konstruktorának hívása a Fable 2 adatokkal
        super().__init__(
            master_window=master_window,
            title="Fable 2 Weapons",
            data=category_data,
            window_map=window_map,
            label_text="Choose a Fable 2 weapon type!"
        )

class WeaponRootWindow(GenericRootWindow):
    """
    A fegyverválasztás fő ablaka, amely szétválasztja a Fable 2 és Fable 3 opciókat.
    """
    def __init__(self,
                 master_window,
                 data: Dict[str, Any],
                 global_fable2_melee_weapon: customtkinter.StringVar,
                 global_fable2_ranged_weapon: customtkinter.StringVar,
                 global_fable3_all_weapon_status: customtkinter.StringVar):

        self.global_fable2_melee_weapon = global_fable2_melee_weapon
        self.global_fable2_ranged_weapon = global_fable2_ranged_weapon
        self.global_fable3_all_weapon_status = global_fable3_all_weapon_status

        # A fő ablak-leképezés most már különböző osztályokra mutat
        window_map = {
            "Fable 2": {
                'class': Fable2RootWindow, # <-- A Fable 2 gomb egy köztes ablakot nyit meg
                'constructor_args': [
                    'self',
                    'category_name',
                    'category_data',
                    'global_fable2_melee_weapon',
                    'global_fable2_ranged_weapon',
                    'global_fable3_all_weapon_status'
                ],
            },
            "Fable 3": {
                'class': WeaponsSelectionWindow, # <-- A Fable 3 gomb egyből a választó ablakot
                'constructor_args': [
                    'self',
                    'category_name',
                    'category_data',
                    'global_fable2_melee_weapon',
                    'global_fable2_ranged_weapon',
                    'global_fable3_all_weapon_status'
                ],
                'sync_radio': True
            }
        }

        # A fő GenericRootWindow konstruktorának hívása
        super().__init__(
            master_window=master_window,
            title="Weapons",
            data=data,
            window_map=window_map,
            label_text="Choose a game!"
        )