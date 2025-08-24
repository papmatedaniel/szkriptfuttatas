import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.character.character_selection import CharacterSelectionWindow


class CreaturesCategoryWindow(BaseNavWindow):
    """
    The "Creatures" category window, which contains sub-category buttons.
    """
    def __init__(self, master_window, creatures_data_subdict, global_selected_character_command):
        super().__init__(master_window, "Creature categories", width=400, height=450)
        self.creatures_data_subdict = creatures_data_subdict
        self.global_selected_character_command = global_selected_character_command # Store global variable reference
        
        self.label.configure(text="Choose creature category!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1) # Only 1 column, as there are buttons below

        num_buttons = len(self.creatures_data_subdict)
        self.content_frame.grid_rowconfigure(tuple(range(1, num_buttons + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_buttons + 1, weight=1) # Extra row for padding

        row_offset = 1
        for sub_category_name in self.creatures_data_subdict.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=sub_category_name,
                command=lambda name=sub_category_name: self.show_creature_sub_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1

        # References to sub-category windows
        self.hobbes_window = None
        self.wolves_window = None
        self.balverines_window = None
        self.aurora_window = None
        self.extra_window = None

    def show_creature_sub_category_window(self, sub_category_name):
        """
        Displays the selected creature sub-category window.
        """
        self.withdraw() # Hides the current window

        if sub_category_name == "Hobbes":
            if self.hobbes_window is None or not self.hobbes_window.winfo_exists():
                # Creates the Hobbes sub-window with radio buttons, passing the global character command
                self.hobbes_window = CreaturesSubSelectionWindow(self, sub_category_name, self.creatures_data_subdict[sub_category_name], self.global_selected_character_command)
            self.hobbes_window.deiconify()
            self.hobbes_window.sync_radio_buttons() # Sync on display
            self.child_windows["Hobbes"] = self.hobbes_window
        elif sub_category_name == "Wolves":
            if self.wolves_window is None or not self.wolves_window.winfo_exists():
                # Creates the Wolves sub-window with radio buttons, passing the global character command
                self.wolves_window = CreaturesSubSelectionWindow(self, sub_category_name, self.creatures_data_subdict[sub_category_name], self.global_selected_character_command)
            self.wolves_window.deiconify()
            self.wolves_window.sync_radio_buttons() # Sync on display
            self.child_windows["Wolves"] = self.wolves_window
        elif sub_category_name == "Balverines":
            if self.balverines_window is None or not self.balverines_window.winfo_exists():
                # Creates the Balverines sub-window with radio buttons, passing the global character command
                self.balverines_window = CreaturesSubSelectionWindow(self, sub_category_name, self.creatures_data_subdict[sub_category_name], self.global_selected_character_command)
            self.balverines_window.deiconify()
            self.balverines_window.sync_radio_buttons() # Sync on display
            self.child_windows["Balverines"] = self.balverines_window
        elif sub_category_name == "Aurora":
            if self.aurora_window is None or not self.aurora_window.winfo_exists():
                # Creates the Aurora sub-window with radio buttons, passing the global character command
                self.aurora_window = CreaturesSubSelectionWindow(self, sub_category_name, self.creatures_data_subdict[sub_category_name], self.global_selected_character_command)
            self.aurora_window.deiconify()
            self.aurora_window.sync_radio_buttons() # Sync on display
            self.child_windows["Aurora"] = self.aurora_window
        elif sub_category_name == "Extra":
            if self.extra_window is None or not self.extra_window.winfo_exists():
                # Creates the Extra sub-window with radio buttons, passing the global character command
                self.extra_window = CreaturesSubSelectionWindow(self, sub_category_name, self.creatures_data_subdict[sub_category_name], self.global_selected_character_command)
            self.extra_window.deiconify()
            self.extra_window.sync_radio_buttons() # Sync on display
            self.child_windows["Extra"] = self.extra_window


class CreaturesSubSelectionWindow(CharacterSelectionWindow):
    """
    Base class for creature sub-categories that contain radio buttons.
    This uses the CharacterSelectionWindow class, only customizing the title.
    """
    def __init__(self, master_window, sub_category_name, data, global_selected_character_command):
        # CreatureSubSelectionWindow can also be two-column if it has many items
        super().__init__(master_window, f"Creatures - {sub_category_name} Choose", data, global_selected_character_command)
        self.label.configure(text=f"Choose the {sub_category_name} creature!")

