import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
import math

class TeleportSelectionWindow(BaseNavWindow):
    """
    For teleport categories that contain radio buttons.
    Dynamically handles one or two-column layouts and synchronizes with global character selection.
    """
    def __init__(self, master_window, category_name, data, global_selected_teleport_command):
        self.data = data
        self.global_selected_teleport_command = global_selected_teleport_command # Store global variable reference
        num_options = len(self.data)
        window_width = 400
        # If more than 8 items, use two columns, and the window will be wider
        if num_options > 8:
            window_width = 600 # Slightly wider window for two columns and padding

        # Call BaseNavWindow constructor with appropriate width
        super().__init__(master_window, f"{category_name} Choose", width=window_width, height=500)

        self.label.configure(text=f"Choose {category_name} type!")

        self.radio_var = customtkinter.StringVar(value="None selected")
        self.radio_buttons = {} # Dictionary to store radio button objects

        if num_options > 8: # Two-column layout
            self.content_frame.grid_columnconfigure((0, 1), weight=1) # Set two columns
            self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=2) # Span label across two columns
            half_point = math.ceil(num_options / 2)
            options_list = list(self.data.keys())

            for i, option_key in enumerate(options_list):
                row = (i % half_point) + 1 # +1 because row 0 is the label
                col = 0 if i < half_point else 1
                radiobutton = customtkinter.CTkRadioButton(
                    self.content_frame,
                    text=option_key,
                    command=self.radiobutton_event,
                    variable=self.radio_var,
                    value=self.data[option_key]
                )
                # Smaller padx for two columns to fit
                radiobutton.grid(row=row, column=col, pady=5, padx=15, sticky="w")
                self.radio_buttons[self.data[option_key]] = radiobutton # Add to dictionary
            last_row = half_point + 1
        else: # Single-column layout
            self.content_frame.grid_columnconfigure(0, weight=1) # Set one column
            self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1) # Span label across one column
            row_offset = 1
            for option_key in self.data.keys():
                radiobutton = customtkinter.CTkRadioButton(
                    self.content_frame,
                    text=option_key,
                    command=self.radiobutton_event,
                    variable=self.radio_var,
                    value=self.data[option_key]
                )
                radiobutton.grid(row=row_offset, column=0, pady=5, padx=20, sticky="w")
                self.radio_buttons[self.data[option_key]] = radiobutton # Add to dictionary
                row_offset += 1
            last_row = row_offset

        # Add the 'Stop' button
        # self.deactivate_button = customtkinter.CTkButton(
        #     self.content_frame,
        #     text="Stop",
        #     command=self.deactivate_teleport_event
        # )
        # self.deactivate_button.grid(row=last_row, column=0, pady=20, padx=20, sticky="ew", columnspan=2 if num_options > 8 else 1)
        # last_row += 1

        self.selected_label = customtkinter.CTkLabel(
            self.content_frame,
            text=f"Selected: {self.radio_var.get()}",
            font=customtkinter.CTkFont(size=14)
        )
        # Place selected_label below radio buttons and the 'Stop' button
        self.selected_label.grid(row=last_row, column=0, padx=20, pady=10, sticky="ew", columnspan=2 if num_options > 8 else 1)
        self.content_frame.grid_rowconfigure(last_row + 1, weight=1) # Extra row for padding

        self.sync_radio_buttons() # Sync on initial display

    def radiobutton_event(self):
        """
        Event handler for radio buttons. Updates the selected value and the global variable.
        """
        selected_value = self.radio_var.get()
        self.selected_label.configure(text=f"Selected: {selected_value}")
        # Only update the global character selection if global_selected_teleport_command exists
        if self.global_selected_teleport_command is not None:
            self.global_selected_teleport_command.set(selected_value)
        print(f"Selected character: {selected_value}")

    def deactivate_teleport_event(self):
        """
        Deactivates the current teleport selection.
        """
        if self.global_selected_teleport_command is not None:
            # Set the global variable to a 'None selected' state
            self.global_selected_teleport_command.set("None selected")
            # Also set the internal radio_var to match
            self.radio_var.set("None selected")
            self.selected_label.configure(text=f"Selected: None selected")
            print("Teleportation stopped.")

    def sync_radio_buttons(self):
        """
        Synchronizes radio button state with global character selection.
        """
        if self.global_selected_teleport_command is not None:
            global_value = self.global_selected_teleport_command.get()
            # Find the display key based on the value in the `data` dictionary
            display_value = "None selected"
            for key, value in self.data.items():
                if value == global_value:
                    display_value = key
                    break

            if global_value in self.radio_buttons:
                # If the globally selected value matches one of the radio button values
                self.radio_var.set(global_value)
            else:
                # If the globally selected value does not match any radio button in this window,
                # then deselect all radio buttons in this window.
                self.radio_var.set("None selected")
            self.selected_label.configure(text=f"Selected: {display_value}")
        else:
            # If there is no global character selection, just update the label with the current value.
            self.selected_label.configure(text=f"Selected: {self.radio_var.get()}")