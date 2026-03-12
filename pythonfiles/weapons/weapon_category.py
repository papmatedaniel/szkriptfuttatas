import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.weapons.weapon_selection import WeaponsSelectionWindow


class Fable2WeaponCategoryWindow(BaseNavWindow):
    """
    The "Fable2Weapon" category window, which contains sub-category buttons.
    """
    def __init__(self, master_window, fable2weapon_data_subdict, global_fable2_melee_weapon, global_fable2_ranged_weapon):
        super().__init__(master_window, "Weapon categories", width=400, height=450)
        self.fable2weapon_data_subdict = fable2weapon_data_subdict
        self.global_fable2_melee_weapon = global_fable2_melee_weapon
        self.global_fable2_ranged_weapon = global_fable2_ranged_weapon

        self.label.configure(text="Choose the weapon category!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        num_buttons = len(self.fable2weapon_data_subdict)
        self.content_frame.grid_rowconfigure(tuple(range(1, num_buttons + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_buttons + 1, weight=1) # Extra row for padding

        row_offset = 1
        for sub_category_name in self.fable2weapon_data_subdict.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=sub_category_name,
                command=lambda name=sub_category_name: self.show_fable2weapon_sub_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1


        # References to sub-category windows
        self.melee_window = None
        self.ranged_window = None

    def show_fable2weapon_sub_category_window(self, sub_category_name):
        """
        Displays the selected weapon sub-category window.
        """
        self.withdraw() # Hides the current window

        if sub_category_name == "Melee":
            if self.melee_window is None or not self.melee_window.winfo_exists():
                # Creates the melee sub-window with radio buttons
                # Pass 'melee' as the category_name to WeaponsSelectionWindow
                self.melee_window = Fable2WeaponSubSelectionWindow(self, sub_category_name, self.fable2weapon_data_subdict[sub_category_name],
                                                                   self.global_fable2_melee_weapon, None) 
            self.melee_window.deiconify()
            self.child_windows["Melee"] = self.melee_window
        elif sub_category_name == "Ranged":
            if self.ranged_window is None or not self.ranged_window.winfo_exists():
                # Creates the ranged sub-window with radio buttons
                # Pass 'ranged' as the category_name to WeaponsSelectionWindow
                self.ranged_window = Fable2WeaponSubSelectionWindow(self, sub_category_name, self.fable2weapon_data_subdict[sub_category_name],
                                                                   None, self.global_fable2_ranged_weapon) 
            self.ranged_window.deiconify()
            self.child_windows["Ranged"] = self.ranged_window


class Fable2WeaponSubSelectionWindow(WeaponsSelectionWindow):
    """
    Base class for Fable 2 sub-categories that contain radio buttons.
    This uses the WeaponsSelectionWindow class, only customizing the title.
    """
    def __init__(self, master_window, sub_category_name, data, global_fable2_melee_weapon, global_fable2_ranged_weapon):
        # Pass sub_category_name as category_name to WeaponsSelectionWindow
        super().__init__(master_window, sub_category_name, data, 
                         global_fable2_melee_weapon, global_fable2_ranged_weapon)
        self.label.configure(text=f"Choose the {sub_category_name} weapon!")

