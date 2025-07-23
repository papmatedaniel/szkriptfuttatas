import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.character.main.main_category import MainCategoryWindow
from pythonfiles.character.character_selection import CharacterSelectionWindow
from pythonfiles.character.creatures_category import CreaturesCategoryWindow


class CharacterRootWindow(BaseNavWindow):
    """
    The main "Characters" window, which displays character categories.
    """
    def __init__(self, master_window, character_data, global_selected_character_command,
                 global_godmode_status, global_left_gauntlet_status, global_right_gauntlet_status):
        super().__init__(master_window, "Character categories", width=400, height=500) # Increased height
        self.character_data = character_data
        self.global_selected_character_command = global_selected_character_command
        self.global_godmode_status = global_godmode_status
        self.global_left_gauntlet_status = global_left_gauntlet_status
        self.global_right_gauntlet_status = global_right_gauntlet_status

        self.label.configure(text="Choose your character!")
        # The title is expanded to 1 column by default
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # Configure rows under content_frame dynamically
        num_categories = len(self.character_data)
        # Each category button has its own row, plus an extra row for padding
        self.content_frame.grid_rowconfigure(tuple(range(1, num_categories + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_categories + 1, weight=0) # For the new deactivate button
        self.content_frame.grid_rowconfigure(num_categories + 2, weight=1) # Extra row for padding

        # Buttons for main categories (Main, Hero, Npc, Soldiers, Creatures)
        row_offset = 1

        for category_name in self.character_data.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=category_name,
                command=lambda name=category_name: self.show_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1
        
        # New Deactivate Character Button
        self.deactivate_char_button = customtkinter.CTkButton(
            self.content_frame,
            text="Stop",
            command=self.deactivate_character_selection,
            fg_color="red" # Make it red for emphasis
        )
        self.deactivate_char_button.grid(row=row_offset + 1, column=0, padx=20, pady=15, sticky="ew") # Placed below other buttons


        # Child windows for categories
        self.main_window = None
        self.hero_window = None
        self.npc_window = None
        self.soldiers_window = None
        self.creatures_window = None

    def show_category_window(self, category_name):
        """
        Displays the selected character category window.
        """
        self.withdraw() # Hides the current window
        if category_name == "Main":
            if self.main_window is None or not self.main_window.winfo_exists():
                # Creates the Main category window with buttons, passing the global state variables
                self.main_window = MainCategoryWindow(self, self.character_data[category_name],
                                                      self.global_godmode_status, self.global_left_gauntlet_status, self.global_right_gauntlet_status)
            self.main_window.deiconify()
            self.child_windows["Main"] = self.main_window # Store reference
        elif category_name == "Heroes":
            if self.hero_window is None or not self.hero_window.winfo_exists():
                # Creates the Hero window with radio buttons, passing the global character command
                self.hero_window = CharacterSelectionWindow(self, category_name, self.character_data[category_name], self.global_selected_character_command)
            self.hero_window.deiconify()
            self.hero_window.sync_radio_buttons() # Sync on display
            self.child_windows["Heroes"] = self.hero_window # Store reference
        elif category_name == "Npc":
            if self.npc_window is None or not self.npc_window.winfo_exists():
                # Creates the Npc window with radio buttons, passing the global character command
                self.npc_window = CharacterSelectionWindow(self, category_name, self.character_data[category_name], self.global_selected_character_command)
            self.npc_window.deiconify()
            self.npc_window.sync_radio_buttons() # Sync on display
            self.child_windows["Npc"] = self.npc_window
        elif category_name == "Soldiers":
            if self.soldiers_window is None or not self.soldiers_window.winfo_exists():
                # Creates the Soldiers window with radio buttons, passing the global character command
                self.soldiers_window = CharacterSelectionWindow(self, category_name, self.character_data[category_name], self.global_selected_character_command)
            self.soldiers_window.deiconify()
            self.soldiers_window.sync_radio_buttons() # Sync on display
            self.child_windows["Soldiers"] = self.soldiers_window
        elif category_name == "Creatures":
            if self.creatures_window is None or not self.creatures_window.winfo_exists():
                # Creates the Creatures category window with buttons, passing the global character command
                self.creatures_window = CreaturesCategoryWindow(self, self.character_data[category_name], self.global_selected_character_command)
            self.creatures_window.deiconify()
            self.child_windows["Creatures"] = self.creatures_window

    def deactivate_character_selection(self):
        """
        Deactivates the current character selection, setting the global variable to "None selected".
        Also updates all CharacterSelectionWindow instances to reflect this change.
        """
        self.global_selected_character_command.set("None selected")
        print("Stop.")

        # Update all CharacterSelectionWindow instances if they are open
        for window_name, window_instance in self.child_windows.items():
            if window_instance and window_instance.winfo_exists() and isinstance(window_instance, CharacterSelectionWindow):
                window_instance.sync_radio_buttons() # Ensure they deselect their radio buttons

        # If the "Show Settings" window is open, update its display
        if self.master_window.show_settings_window and self.master_window.show_settings_window.winfo_exists():
            self.master_window.show_settings_window.update_display()
