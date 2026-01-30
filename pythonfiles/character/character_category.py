import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.character.character_selection import CharacterSelectionWindow


class CharacterCategoryWindow(BaseNavWindow):
    """
    The "Character" category window, which contains sub-category buttons.
    """
    def __init__(self, master_window, character_data_subdict, global_selected_character_command):
        super().__init__(master_window, "Character categories", width=400, height=450)
        self.character_data_subdict = character_data_subdict
        self.global_selected_character_command = global_selected_character_command

        self.label.configure(text="Choose character category!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # A gombok dinamikus létrehozása a szótár kulcsai alapján
        num_buttons = len(self.character_data_subdict)
        self.content_frame.grid_rowconfigure(tuple(range(1, num_buttons + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_buttons + 1, weight=1)

        row_offset = 1
        for sub_category_name in self.character_data_subdict.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=sub_category_name,
                command=lambda name=sub_category_name: self.show_character_sub_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1

        # A gyerekképernyők tárolására már a BaseNavWindow-ban létező
        # self.child_windows szótárat használjuk, nincs szükség külön változókra.

    def show_character_sub_category_window(self, sub_category_name: str):
        """
        Displays the selected character sub-category window using a generic approach.
        """
        self.withdraw()  # Az aktuális ablak elrejtése

        # Megkeressük a gyerekképernyőt a szótárban a neve alapján
        window_instance = self.child_windows.get(sub_category_name)

        # Ha még nem létezik, vagy be lett zárva, létrehozzuk
        if window_instance is None or not window_instance.winfo_exists():
            window_instance = CharacterSubSelectionWindow(
                master_window=self,
                sub_category_name=sub_category_name,
                data=self.character_data_subdict[sub_category_name],
                global_selected_character_command=self.global_selected_character_command
            )
            # Az új példányt elmentjük a szótárba
            self.child_windows[sub_category_name] = window_instance

        # Az ablak megjelenítése és a gombok szinkronizálása
        window_instance.deiconify()
        window_instance.sync_radio_buttons()


class CharacterSubSelectionWindow(CharacterSelectionWindow):
    """
    Sub-category window for characters that contain radio buttons.
    This uses the CharacterSelectionWindow class, only customizing the title.
    """
    def __init__(self, master_window, sub_category_name, data, global_selected_character_command):
        super().__init__(master_window, f"Character - {sub_category_name} Choose", data, global_selected_character_command)
        self.label.configure(text=f"Choose from {sub_category_name} characters!")