import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.weapon_morphing.weapon_morphing_selection import WeaponMorphingSelectionWindow

class WeaponMorphingCategoryWindow(BaseNavWindow):
    """
    Alternatív kategóriaválasztó ablak a Weapon Morphing opciókhoz.
    """
    def __init__(self, master_window, morph_data_dict, global_morph_vars):
        super().__init__(master_window, "Morph categories", width=400, height=450)
        self.morph_data_dict = morph_data_dict
        self.global_morph_vars = global_morph_vars

        self.label.configure(text="Choose the morph category!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        num_buttons = len(self.morph_data_dict)
        self.content_frame.grid_rowconfigure(tuple(range(1, num_buttons + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_buttons + 1, weight=1) 

        row_offset = 1
        self.child_windows = {}

        for category_name in self.morph_data_dict.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=category_name,
                command=lambda name=category_name: self.show_morph_selection_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1

    def show_morph_selection_window(self, category_name):
        """Megjeleníti a kiválasztott morph kategória rádiógombos ablakát."""
        self.withdraw() 

        if category_name not in self.child_windows or not self.child_windows[category_name].winfo_exists():
            self.child_windows[category_name] = WeaponMorphingSubSelectionWindow(
                self, 
                category_name, 
                self.morph_data_dict[category_name],
                self.global_morph_vars
            )
        self.child_windows[category_name].deiconify()


class WeaponMorphingSubSelectionWindow(WeaponMorphingSelectionWindow):
    def __init__(self, master_window, category_name, data, global_morph_vars):
        super().__init__(master_window, category_name, data, global_morph_vars)
        self.label.configure(text=f"Choose the {category_name}!")