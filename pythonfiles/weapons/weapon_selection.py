import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
import math

class WeaponsSelectionWindow(BaseNavWindow):
    """
    Base class for weapon categories that contain radio buttons.
    Handles Fable 2 and Fable 3 weapon selection. For Fable 3, there is only a "GiveAllWeapons" option.
    """
    def __init__(self, master_window, category_name, data, 
                 global_fable2_melee_weapon=None, global_fable2_ranged_weapon=None, 
                 global_fable3_all_weapon_status=None):
        self.data = data
        # Store the category name directly as passed
        self.current_category_name = category_name 
        self.global_fable2_melee_weapon = global_fable2_melee_weapon
        self.global_fable2_ranged_weapon = global_fable2_ranged_weapon
        self.global_fable3_all_weapon_status = global_fable3_all_weapon_status # New Fable 3 global variable

        num_options = len(self.data)
        window_width = 400
        # If more than 8 items, use two columns, and the window will be wider
        if num_options > 8:
            window_width = 600

        super().__init__(master_window, f"{category_name} Choose", width=window_width, height=500)
        self.label.configure(text=f"Choose the {category_name} type!")

        # Initialize display_text_for_button to ensure it's always defined
        self.display_text_for_button = "" 

        # Specific radio button handling for Fable 3
        if self.current_category_name == "Fable 3":
            self.radio_var = customtkinter.StringVar(value=self.global_fable3_all_weapon_status.get())
            
            self.display_text_for_button = "Give all weapons" 
            value_for_global = "active" 

            radiobutton = customtkinter.CTkRadioButton(
                self.content_frame,
                text=self.display_text_for_button, # Use the class attribute
                command=self.radiobutton_event,
                variable=self.radio_var,
                value=value_for_global # Value used for global variable
            )
            radiobutton.grid(row=1, column=0, pady=5, padx=20, sticky="w")
            
            # Deactivation button for Fable 3 "All Weapons"
            # self.deactivate_button = customtkinter.CTkButton(
            #     self.content_frame,
            #     text="Stop", # Changed text for Fable 3
            #     command=self.deactivate_weapon_event
            # )
            # self.deactivate_button.grid(row=2, column=0, pady=20, padx=20, sticky="ew")

            last_row = 2 # Label is row 0, radio button is row 1, deactivate button is row 2
            
        else: # Fable 2 weapons
            self.radio_var = customtkinter.StringVar(value="None selected") # Default value
            if self.current_category_name == "Melee": # Fable 2 melee
                self.radio_var.set(self.global_fable2_melee_weapon.get())
            elif self.current_category_name == "Ranged": # Fable 2 ranged
                self.radio_var.set(self.global_fable2_ranged_weapon.get())

            if num_options > 8: # Two-column layout
                self.content_frame.grid_columnconfigure((0, 1), weight=1)
                self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=2)
                half_point = math.ceil(num_options / 2)
                options_list = list(self.data.keys())

                for i, option_key in enumerate(options_list):
                    row = (i % half_point) + 1
                    col = 0 if i < half_point else 1
                    radiobutton = customtkinter.CTkRadioButton(
                        self.content_frame,
                        text=option_key, # Here, we use option_key directly
                        command=self.radiobutton_event,
                        variable=self.radio_var,
                        value=self.data[option_key]
                    )
                    radiobutton.grid(row=row, column=col, pady=5, padx=15, sticky="w")
                last_row = half_point + 1
            else: # Single-column layout
                self.content_frame.grid_columnconfigure(0, weight=1)
                self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)
                row_offset = 1
                for option_key in self.data.keys():
                    radiobutton = customtkinter.CTkRadioButton(
                        self.content_frame,
                        text=option_key, # Here, we use option_key directly
                        command=self.radiobutton_event,
                        variable=self.radio_var,
                        value=self.data[option_key]
                    )
                    radiobutton.grid(row=row_offset, column=0, pady=5, padx=20, sticky="w")
                    row_offset += 1
                last_row = row_offset
            
            # Deactivation button for Fable 2 weapons (melee/ranged)
            # self.deactivate_button = customtkinter.CTkButton(
            #     self.content_frame,
            #     text="Stop", 
            #     command=self.deactivate_weapon_event
            # )
            # Place the deactivate button below other elements
            # self.deactivate_button.grid(row=last_row, column=0, pady=20, padx=20, sticky="ew", columnspan=2 if num_options > 8 else 1)
            # last_row += 1 # Increment last_row for the status label

        self.selected_label = customtkinter.CTkLabel(
            self.content_frame,
            text=f"Selected: {self.get_display_value(self.radio_var.get())}",
            font=customtkinter.CTkFont(size=14)
        )
        self.selected_label.grid(row=last_row, column=0, padx=20, pady=10, sticky="ew", columnspan=2 if num_options > 8 else 1)
        self.content_frame.grid_rowconfigure(last_row + 1, weight=1)

        self.sync_radio_buttons() # Initial synchronization

    def get_display_value(self, actual_value):
        """Finds the display key based on the current value."""
        if self.current_category_name == "Fable 3":
            if actual_value == "active":
                return "All weapons added"
            elif actual_value == "inactive":
                return "Inactive"
        
        for key, value in self.data.items():
            if value == actual_value:
                return key
        return "None selected" # Default if not found


    def radiobutton_event(self):
        """
        Event handler for radio buttons. Updates the selected value and the global variable.
        """
        selected_value = self.radio_var.get()
        display_value = self.get_display_value(selected_value)
        self.selected_label.configure(text=f"Selected: {display_value}")

        # Update the appropriate global variable
        print(f"DEBUG: WeaponsSelectionWindow.radiobutton_event triggered in category: '{self.current_category_name}'")
        print(f"DEBUG: selected_value from radio_var: '{selected_value}'")

        if self.current_category_name == "Melee":
            self.global_fable2_melee_weapon.set(selected_value)
            print(f"DEBUG: Fable2 Melee weapon global set to: '{self.global_fable2_melee_weapon.get()}'")
        elif self.current_category_name == "Ranged":
            self.global_fable2_ranged_weapon.set(selected_value)
            print(f"DEBUG: Fable2 Ranged weapon global set to: '{self.global_fable2_ranged_weapon.get()}'")
        elif self.current_category_name == "Fable 3":
            # Fable 3 all weapon logic
            self.global_fable3_all_weapon_status.set(selected_value)
            print(f"DEBUG: Fable3 All Weapon status global set to: '{self.global_fable3_all_weapon_status.get()}'")
            if selected_value == "active":
                print(self.data.get("Give all weapons")) # Prints the command
        else:
            print(f"DEBUG: No specific global weapon variable found to update for '{self.current_category_name}'")
            print(f"Chosen weapon: {display_value} ({selected_value})")

    def deactivate_weapon_event(self):
        """
        Deactivates the current weapon selection for Fable 2 or Fable 3.
        """
        if self.current_category_name == "Fable 3":
            self.global_fable3_all_weapon_status.set("inactive")
            self.radio_var.set("inactive") # Explicitly set radio_var to inactive value
            self.selected_label.configure(text=f"Selected: {self.get_display_value('inactive')}")
            print("Stop")
        elif self.current_category_name == "Melee":
            self.global_fable2_melee_weapon.set("None selected")
            self.radio_var.set("None selected")
            self.selected_label.configure(text=f"Selected: {self.get_display_value('None selected')}")
            print("Stop.")
        elif self.current_category_name == "Ranged":
            self.global_fable2_ranged_weapon.set("None selected")
            self.radio_var.set("None selected")
            self.selected_label.configure(text=f"Selected: {self.get_display_value('None selected')}")
            print("Stop")
        
        # After deactivating, ensure the sync method is called to reflect the change visually.
        # Although setting radio_var should trigger this, it's good practice for consistency.
        self.sync_radio_buttons()


    def sync_radio_buttons(self):
        """
        Synchronizes radio button state with global weapon selection.
        """
        global_value = "None selected"

        if self.current_category_name == "Melee":
            global_value = self.global_fable2_melee_weapon.get()
        elif self.current_category_name == "Ranged":
            global_value = self.global_fable2_ranged_weapon.get()
        elif self.current_category_name == "Fable 3":
            global_value = self.global_fable3_all_weapon_status.get()
            
        # If Fable 3 all weapon, then the internal value is "active" or "inaktív"
        if self.current_category_name == "Fable 3":
            if global_value == "active":
                self.radio_var.set("active")
            else:
                self.radio_var.set("inactive") # Or the actual inactive state value
        else:
            # Set the radio button variable to the global value if it is valid
            if global_value in self.data.values():
                self.radio_var.set(global_value)
            else:
                self.radio_var.set("None selected") # Or a default value

        self.selected_label.configure(text=f"Selected: {self.get_display_value(self.radio_var.get())}")


