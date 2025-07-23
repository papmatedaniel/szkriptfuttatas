import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.weapons.weapon_selection import WeaponsSelectionWindow
from pythonfiles.weapons.weapon_category import Fable2WeaponCategoryWindow



class WeaponRootWindow(BaseNavWindow):
    """
    The main "Weapons" window, which displays weapon categories.
    """

    def __init__(self, master_window, weapon_data, global_fable2_melee_weapon, global_fable2_ranged_weapon, global_fable3_all_weapon_status):
        super().__init__(master_window, "Weapon categories", width=400, height=450)
        self.weapon_data = weapon_data
        self.global_fable2_melee_weapon = global_fable2_melee_weapon
        self.global_fable2_ranged_weapon = global_fable2_ranged_weapon
        self.global_fable3_all_weapon_status = global_fable3_all_weapon_status

        self.label.configure(text="Choose the weapon category!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)


        self.content_frame.grid_rowconfigure((1, 2), weight=1) # Rows for buttons

        # Buttons for main categories (Fable2, Fable3)
        row_offset = 1 # Buttons start from row 1, because row 0 is the label

        for category_name in self.weapon_data.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=category_name,
                command=lambda name=category_name: self.show_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1

        # Set content_frame grid_rowconfigure to match the actual row number + 1 for padding
        self.content_frame.grid_rowconfigure(row_offset, weight=1)

        # Child windows for categories
        self.fable2weapons_window = None
        self.fable3weapons_window = None

    def show_category_window(self, category_name):
        """
        Displays the selected weapon category window.
        """
        self.withdraw() # Hides the current window
        if category_name == "Fable 2":
            if self.fable2weapons_window is None or not self.fable2weapons_window.winfo_exists():
                # Creates the Fable2 category window with buttons, passing the global weapon variables
                self.fable2weapons_window = Fable2WeaponCategoryWindow(self, self.weapon_data[category_name],
                                                                       self.global_fable2_melee_weapon, self.global_fable2_ranged_weapon)

            self.fable2weapons_window.deiconify()
            self.child_windows["Fable 2"] = self.fable2weapons_window # Store reference
        elif category_name == "Fable 3":
            if self.fable3weapons_window is None or not self.fable3weapons_window.winfo_exists():
                # Creates the Fable3weapons window with radio buttons, passing the global all weapon variable
                self.fable3weapons_window = WeaponsSelectionWindow(self, category_name, self.weapon_data[category_name],
                                                                   None, None, self.global_fable3_all_weapon_status) # No melee/ranged here
            self.fable3weapons_window.deiconify()
            self.child_windows["Fable 3"] = self.fable3weapons_window # Store reference


