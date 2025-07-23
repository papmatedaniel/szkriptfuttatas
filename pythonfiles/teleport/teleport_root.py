import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.teleport.teleport_selection import TeleportSelectionWindow


class TeleportRootWindow(BaseNavWindow):
    """
    The main "Teleport window, which display teleport categories.
    """
    def __init__(self, master_window, teleport_data, global_selected_teleport_command):
        super().__init__(master_window, "Character categories", width=400, height=500) # Increased height
        self.teleport_data = teleport_data
        self.global_selected_teleport_command = global_selected_teleport_command

        self.label.configure(text="Choose your teleport!")
        # The title is expanded to 1 column by default
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # Configure rows under content_frame dynamically
        num_categories = len(self.teleport_data)
        # Each category button has its own row, plus an extra row for padding
        self.content_frame.grid_rowconfigure(tuple(range(1, num_categories + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_categories + 1, weight=0) # For the new deactivate button
        self.content_frame.grid_rowconfigure(num_categories + 2, weight=1) # Extra row for padding

        # Buttons for main categories (Bowerstone, Mistpeak, Millfields, Mourding, Aurora, Demondoors, Dlc, Extra, Maptable)
        row_offset = 1

        for category_name in self.teleport_data.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=category_name,
                command=lambda name=category_name: self.show_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1
        
        # New Deactivate Character Button
        self.deactivate_teleport_button = customtkinter.CTkButton(
            self.content_frame,
            text="Stop",
            command=self.deactivate_teleport_selection,
            fg_color="red" # Make it red for emphasis
        )
        self.deactivate_teleport_button.grid(row=row_offset + 1, column=0, padx=20, pady=15, sticky="ew") # Placed below other buttons

        # Child windows for categories
        self.bowerstone_window = None
        self.mistpeak_window = None
        self.millfields_window = None
        self.mourningwood_window = None
        self.aurora_window = None
        self.demondoors_window = None
        self.dlc_window = None
        self.extra_window = None
        self.maptable_window = None


    def show_category_window(self, category_name):
        """
        Displays the selected character category window.
        """
        self.withdraw() # Hides the current window
        if category_name == "Bowerstone":
            if self.bowerstone_window is None or not self.bowerstone_window.winfo_exists():
                # Creates the Bowerstone window with radio buttons, passing the global character command
                self.bowerstone_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.bowerstone_window.deiconify()
            self.bowerstone_window.sync_radio_buttons() # Sync on display
            self.child_windows["Bowerstone"] = self.bowerstone_window # Store reference
        elif category_name == "Mistpeak":
            if self.mistpeak_window is None or not self.mistpeak_window.winfo_exists():
                # Creates the Mistpeak window with radio buttons, passing the global character command
                self.mistpeak_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.mistpeak_window.deiconify()
            self.mistpeak_window.sync_radio_buttons() # Sync on display
            self.child_windows["Mistpeak"] = self.mistpeak_window # Store reference
        elif category_name == "Millfields":
            if self.millfields_window is None or not self.millfields_window.winfo_exists():
                # Creates the Millfields window with radio buttons, passing the global character command
                self.millfields_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.millfields_window.deiconify()
            self.millfields_window.sync_radio_buttons() # Sync on display
            self.child_windows["Mourningwood"] = self.millfields_window # Store reference
        elif category_name == "Mourningwood":
            if self.mourningwood_window is None or not self.mourningwood_window.winfo_exists():
                # Creates the Mourningwood window with radio buttons, passing the global character command
                self.mourningwood_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.mourningwood_window.deiconify()
            self.mourningwood_window.sync_radio_buttons() # Sync on display
            self.child_windows["Mourningwood"] = self.mourningwood_window # Store reference
        elif category_name == "Aurora":
            if self.aurora_window is None or not self.aurora_window.winfo_exists():
                # Creates the Aurora window with radio buttons, passing the global character command
                self.aurora_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.aurora_window.deiconify()
            self.aurora_window.sync_radio_buttons() # Sync on display
            self.child_windows["Aurora"] = self.aurora_window # Store reference
        elif category_name == "Demon Doors":
            if self.demondoors_window is None or not self.demondoors_window.winfo_exists():
                # Creates the Demon Doors window with radio buttons, passing the global character command
                self.demondoors_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.demondoors_window.deiconify()
            self.demondoors_window.sync_radio_buttons() # Sync on display
            self.child_windows["Demon Doors"] = self.demondoors_window # Store reference
        elif category_name == "DLC":
            if self.dlc_window is None or not self.dlc_window.winfo_exists():
                # Creates the DLC Doors window with radio buttons, passing the global character command
                self.dlc_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.dlc_window.deiconify()
            self.dlc_window.sync_radio_buttons() # Sync on display
            self.child_windows["DLC"] = self.dlc_window # Store reference
        elif category_name == "Extra":
            if self.extra_window is None or not self.extra_window.winfo_exists():
                # Creates the Extra window with radio buttons, passing the global character command
                self.extra_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.extra_window.deiconify()
            self.extra_window.sync_radio_buttons() # Sync on display
            self.child_windows["Extra"] = self.extra_window # Store reference
        elif category_name == "Map Table":
            if self.maptable_window is None or not self.maptable_window.winfo_exists():
                # Creates the Map Table window with radio buttons, passing the global character command
                self.maptable_window = TeleportSelectionWindow(self, category_name, self.teleport_data[category_name], self.global_selected_teleport_command)
            self.maptable_window.deiconify()
            self.maptable_window.sync_radio_buttons() # Sync on display
            self.child_windows["Map Table"] = self.maptable_window # Store reference


    def deactivate_teleport_selection(self):
        """
        Deactivates the current teleport selection, setting the global variable to "None selected".
        Also updates all TeleportSelectionWindow instances to reflect this change.
        """
        self.global_selected_teleport_command.set("None selected")
        print("Stop.")

        # Update all CharacterSelectionWindow instances if they are open
        for window_name, window_instance in self.child_windows.items():
            if window_instance and window_instance.winfo_exists() and isinstance(window_instance, TeleportSelectionWindow):
                window_instance.sync_radio_buttons() # Ensure they deselect their radio buttons

        # If the "Show Settings" window is open, update its display
        if self.master_window.show_settings_window and self.master_window.show_settings_window.winfo_exists():
            self.master_window.show_settings_window.update_display()