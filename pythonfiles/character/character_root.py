from pythonfiles.app_.generic_root_window import GenericRootWindow
from pythonfiles.character.main.main_category import MainCategoryWindow
from pythonfiles.character.character_selection import CharacterSelectionWindow
from pythonfiles.character.character_category import CharacterCategoryWindow  # <--- ÚJ IMPORT

class CharacterRootWindow(GenericRootWindow):
    """
    The main "Characters" window, which displays character categories.
    This class now inherits from GenericRootWindow to avoid code duplication.
    """
    def __init__(self, master_window, character_data, global_selected_character_command,
                 global_godmode_status, global_left_gauntlet_status, global_right_gauntlet_status):
        
        # Unique attributes for this specific window
        self.character_data = character_data
        self.global_selected_character_command = global_selected_character_command
        self.global_godmode_status = global_godmode_status
        self.global_left_gauntlet_status = global_left_gauntlet_status
        self.global_right_gauntlet_status = global_right_gauntlet_status

        # A mapping for child windows, with category-specific class and parameters
        window_map = {
            "Main": {
                "class": MainCategoryWindow,
                "constructor_args": ['self', 'category_data', 'global_godmode_status', 'global_left_gauntlet_status', 'global_right_gauntlet_status'],
                "sync_radio": False
            },
            "Character": {
                "class": CharacterCategoryWindow,   # <--- ITT használjuk az új class-t
                "constructor_args": ['self', 'category_data', 'global_selected_character_command'],
                "sync_radio": False
            }
        }

        # Call the parent class constructor
        super().__init__(
            master_window=master_window,
            title="Character categories",
            data=character_data,
            window_map=window_map,
            deactivate_button_command=self.deactivate_character_selection,
            label_text="Choose your character!"
        )

    def deactivate_character_selection(self):
        """
        Deactivates the current character selection.
        This logic is specific to the Character window.
        """
        self.global_selected_character_command.set("None selected")
        print("Stop.")

        # Update all relevant child windows
        for window_instance in self.child_windows.values():
            if isinstance(window_instance, CharacterSelectionWindow) and window_instance.winfo_exists():
                window_instance.sync_radio_buttons()

        # Update the master window's settings display
        if self.master_window.show_settings_window and self.master_window.show_settings_window.winfo_exists():
            self.master_window.show_settings_window.update_display()
