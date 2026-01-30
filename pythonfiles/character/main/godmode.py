import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow


class GodModeSubSelectionWindow(BaseNavWindow): # Changed to inherit directly from BaseNavWindow
    """
    Base class for main sub-categories that contain radio buttons.
    """
    def __init__(self, master_window, sub_category_name, data, global_godmode_status):
        # No global_selected_character_command needed here
        super().__init__(master_window, f"Main - {sub_category_name} Choose", width=400, height=300)
        self.data = data
        self.global_godmode_status = global_godmode_status # Reference to global status
        self.label.configure(text=f"Choose the {sub_category_name} type!")

        # Find key based on 'true' and 'false' values
        godmode_active_key = ""
        godmode_deactive_key = ""
        # JAVÍTANi
        for key, value in data.items():
            if "true" in value:
                godmode_active_key = key
            elif "false" in value:
                godmode_deactive_key = key

        self.radio_var = customtkinter.StringVar(value=self.global_godmode_status.get()) # Initial value from global
        
        # Create radio buttons
        row_offset = 1
        for option_key, option_value in self.data.items():
            radiobutton = customtkinter.CTkRadioButton(
                self.content_frame,
                text=option_key,
                command=self.radiobutton_event,
                variable=self.radio_var,
                value=("ON" if "true" in option_value else "OFF") # Simplified value for global variable
            )
            radiobutton.grid(row=row_offset, column=0, pady=5, padx=20, sticky="w")
            row_offset += 1
        
        self.selected_label = customtkinter.CTkLabel(
            self.content_frame,
            text=f"Selected: {self.radio_var.get()}",
            font=customtkinter.CTkFont(size=14)
        )
        self.selected_label.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
        self.content_frame.grid_rowconfigure(row_offset + 1, weight=1)

    def radiobutton_event(self):
        """
        Event handler for radio buttons. Updates the selected value and the global status.
        """
        selected_display_value = self.radio_var.get()
        self.selected_label.configure(text=f"Selected: {selected_display_value}")
        self.global_godmode_status.set(selected_display_value) # Updates global status

        # Find the actual command based on data
        actual_command = ""
        for key, value in self.data.items():
            if ("true" in value and selected_display_value == "ON") or \
               ("false" in value and selected_display_value == "OFF"):
                actual_command = value
                break
        print(f"{self.master_window.title()} - {self.title()} selected: {actual_command}")

