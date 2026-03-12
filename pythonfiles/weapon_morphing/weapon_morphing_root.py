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

        # 1. Alap UI létrehozása (a label_text a row=0-ba kerül alapból)
        super().__init__(
            master_window=master_window,
            title="Weapon Morphing",
            data=data,
            window_map=window_map,
            label_text="Choose a morph category!"
        )

        # 2. Figyelmeztető label beszúrása (row=1 a content_frame-en belül)
        self.warning = customtkinter.CTkLabel(
            self.content_frame, 
            text="(Using this feature will remove all weapons from the Sanctuary.)", 
            font=customtkinter.CTkFont(size=10, slant="italic"),
            text_color="gray" # Halványabb szín a jobb megjelenésért
        )
        self.warning.grid(row=1, column=0, padx=20, pady=(0, 5), sticky="w")

        # 3. Checkbox beszúrása a figyelmeztetés alá (row=2)
        self.reset_checkbox = customtkinter.CTkCheckBox(
            self.content_frame, 
            text="Enable Weapon Morphing (Uncheck to Reset All)",
            variable=self.master_window.global_reset_morphs,
            command=self.toggle_buttons_state 
        )
        self.reset_checkbox.grid(row=2, column=0, padx=20, pady=(0, 15), sticky="w")

        # 4. Gombok eltolása lejjebb
        # Mivel most két új elemet adtunk hozzá (label + checkbox), 
        # a gombokat legalább 2 sorral lejjebb kell tolnunk.
        for child in self.content_frame.winfo_children():
            info = child.grid_info()
            # Csak a kategória gombokat toljuk el (amiket a super() rakott le)
            if isinstance(child, customtkinter.CTkButton):
                current_row = int(info["row"])
                # Ha a row=1-ről indultak a gombok, most a row=3-tól fognak
                child.grid(row=current_row + 2)

        # Kezdeti állapot beállítása
        self.toggle_buttons_state()

    def toggle_buttons_state(self):
        """
        Ha a checkbox be van pipálva (True) -> Gombok aktívak (normal)
        Ha a checkbox NINCS bepipálva (False) -> Gombok elszürkülnek (disabled)
        """
        is_enabled = self.master_window.global_reset_morphs.get()
        new_state = "normal" if is_enabled else "disabled"
        
        for child in self.content_frame.winfo_children():
            if isinstance(child, customtkinter.CTkButton):
                child.configure(state=new_state)