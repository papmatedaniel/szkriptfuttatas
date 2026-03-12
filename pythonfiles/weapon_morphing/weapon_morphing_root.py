import customtkinter
from pythonfiles.app_.generic_root_window import GenericRootWindow
from pythonfiles.weapon_morphing.weapon_morphing_selection import WeaponMorphingSelectionWindow
from typing import Dict, Any

class WeaponMorphingRootWindow(GenericRootWindow):
    """
    A Weapon Morphing fő ablaka.
    """
    def __init__(self,
                 master_window,
                 data: Dict[str, Any],
                 global_morph_vars: Dict[str, customtkinter.StringVar]):
        
        self.global_morph_vars = global_morph_vars

        window_map = {
            category_name: {
                'class': WeaponMorphingSelectionWindow,
                'constructor_args': [
                    'self',
                    'category_name',  
                    'category_data',  
                    'global_morph_vars'
                ],
                'sync_radio': True
            } for category_name in data.keys()
        }

        # 1. Alap UI létrehozása
        super().__init__(
            master_window=master_window,
            title="Weapon Morphing",
            data=data,
            window_map=window_map,
            label_text="Choose a morph category!"
        )

        # 2. Checkbox beszúrása
        # Most a szöveget is átírtam, hogy logikusabb legyen: "Enable Morphing"
        self.reset_checkbox = customtkinter.CTkCheckBox(
            self.content_frame, 
            text="Enable Weapon Morphing (Uncheck to Reset All)",
            variable=self.master_window.global_reset_morphs,
            command=self.toggle_buttons_state 
        )
        self.reset_checkbox.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="w")

        # 3. Gombok eltolása lejjebb
        for child in self.content_frame.winfo_children():
            info = child.grid_info()
            if isinstance(child, customtkinter.CTkButton):
                current_row = int(info["row"])
                child.grid(row=current_row + 1)

        # Kezdeti állapot beállítása
        self.toggle_buttons_state()

    def toggle_buttons_state(self):
        """
        JAVÍTOTT LOGIKA:
        Ha a checkbox be van pipálva (True) -> Gombok aktívak (normal)
        Ha a checkbox NINCS bepipálva (False) -> Gombok elszürkülnek (disabled)
        """
        is_enabled = self.master_window.global_reset_morphs.get()
        new_state = "normal" if is_enabled else "disabled"
        
        for child in self.content_frame.winfo_children():
            if isinstance(child, customtkinter.CTkButton):
                child.configure(state=new_state)