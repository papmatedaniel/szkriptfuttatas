from pythonfiles.app_.generic_root_window import GenericRootWindow
from pythonfiles.teleport.teleport_selection import TeleportSelectionWindow

class TeleportRootWindow(GenericRootWindow):
    """
    The main "Teleport" window, which displays teleport categories.
    This class now inherits from GenericRootWindow to avoid code duplication.
    """
    def __init__(self, master_window, teleport_data, global_selected_teleport_command):
        # Unique attributes for this specific window
        self.teleport_data = teleport_data
        self.global_selected_teleport_command = global_selected_teleport_command

        # The mapping for child windows, using the data and global variable.
        # We now use 'constructor_args' to dynamically pass the required parameters.
        window_map = {
            category_name: {
                "class": TeleportSelectionWindow,
                # Parameters to be passed to the child window's constructor
                # 'self', 'category_name', and 'category_data' are now handled dynamically by the parent class.
                "constructor_args": ['self', 'category_name', 'category_data', 'global_selected_teleport_command'],
                "sync_radio": True  # This specific window type needs radio button syncing
            }
            for category_name in self.teleport_data.keys()
        }

        # Call the parent class constructor with all the necessary information
        super().__init__(
            master_window=master_window,
            title="Teleport categories",
            data=teleport_data,
            window_map=window_map,
            deactivate_button_command=self.deactivate_teleport_selection,
            label_text="Choose your teleport!"
        )

    def deactivate_teleport_selection(self):
        """
        Deactivates the current teleport selection.
        This logic is specific to the Teleport window.
        """
        self.global_selected_teleport_command.set("None selected")
        print("Stop.")

        # Update all relevant child windows
        for window_instance in self.child_windows.values():
            if isinstance(window_instance, TeleportSelectionWindow) and window_instance.winfo_exists():
                window_instance.sync_radio_buttons()

        # Update the master window's settings display
        if self.master_window.show_settings_window and self.master_window.show_settings_window.winfo_exists():
            self.master_window.show_settings_window.update_display()
