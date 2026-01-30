import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.app_.important import weapons_data, characters_data


class ShowSettingsWindow(BaseNavWindow):
    """
    This window shows the currently set values and updates continuously.
    """
    def __init__(self, master_window, 
                 global_selected_character_command,
                 global_godmode_status,
                 global_left_gauntlet_status,
                 global_right_gauntlet_status,
                 global_fable2_melee_weapon,
                 global_fable2_ranged_weapon,
                 global_fable3_all_weapon_status,
                 global_gold_amount,
                 global_teleport_status):

        # ShowSettingsWindow does NOT have a back_button, so it uses BaseNavWindow's default height.
        # master_window here is the App instance.
        super().__init__(master_window, "Current settings", width=500, height=400)
        
        
        # Remove the back button that BaseNavWindow adds by default
        if self.back_button:
            self.back_button.destroy() # Removes the button
        # The content_frame can now occupy the entire window space, except for padding
        self.grid_rowconfigure(0, weight=1) # content_frame is in row 0
        self.grid_rowconfigure(1, weight=0) # No back button row


        self.label.configure(text="Current set values:")
        self.label.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        # References to global variables
        self.global_selected_character_command = global_selected_character_command
        self.global_godmode_status = global_godmode_status
        self.global_left_gauntlet_status = global_left_gauntlet_status
        self.global_right_gauntlet_status = global_right_gauntlet_status
        self.global_fable2_melee_weapon = global_fable2_melee_weapon
        self.global_fable2_ranged_weapon = global_fable2_ranged_weapon
        self.global_fable3_all_weapon_status = global_fable3_all_weapon_status
        self.global_gold_amount = global_gold_amount
        self.global_teleport_status = global_teleport_status

        # Labels for displaying settings
        self.character_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.character_label.grid(row=1, column=0, padx=20, pady=5, sticky="w")

        self.godmode_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.godmode_label.grid(row=2, column=0, padx=20, pady=5, sticky="w")
        
        self.left_gauntlet_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.left_gauntlet_label.grid(row=3, column=0, padx=20, pady=5, sticky="w")

        self.right_gauntlet_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.right_gauntlet_label.grid(row=4, column=0, padx=20, pady=5, sticky="w")

        self.fable2_melee_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.fable2_melee_label.grid(row=5, column=0, padx=20, pady=5, sticky="w")

        self.fable2_ranged_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.fable2_ranged_label.grid(row=6, column=0, padx=20, pady=5, sticky="w")

        self.fable3_all_weapon_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.fable3_all_weapon_label.grid(row=7, column=0, padx=20, pady=5, sticky="w")

        self.gold_amount_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.gold_amount_label.grid(row=8, column=0, padx=20, pady=5, sticky="w")

        self.teleport_status_label = customtkinter.CTkLabel(self.content_frame, text="")
        self.teleport_status_label.grid(row=9, column=0, padx=20, pady=5, sticky="w")

        # Empty row at the end for padding
        self.content_frame.grid_rowconfigure(10, weight=1)

        # Register update function on variable changes
        self.global_selected_character_command.trace_add("write", self.update_display)
        self.global_godmode_status.trace_add("write", self.update_display)
        self.global_left_gauntlet_status.trace_add("write", self.update_display)
        self.global_right_gauntlet_status.trace_add("write", self.update_display)
        self.global_fable2_melee_weapon.trace_add("write", self.update_display)
        self.global_fable2_ranged_weapon.trace_add("write", self.update_display)
        self.global_fable3_all_weapon_status.trace_add("write", self.update_display)
        self.global_gold_amount.trace_add("write", self.update_display)
        self.global_teleport_status.trace_add("write", self.update_display)

        self.update_display() # Initial display

    def update_display(self, *args):
        """
        Updates the settings displayed in the window based on global variables.
        """
        # Character
        char_cmd = self.global_selected_character_command.get()
        display_char = "None selected"
        if char_cmd != "None selected":
            # Find the display name based on the command
            for category, sub_data in characters_data.items():
                if isinstance(sub_data, dict):
                    for name, cmd in sub_data.items():
                        if isinstance(cmd, dict): # E.g., Creatures category
                            for sub_name, sub_cmd in cmd.items():
                                if sub_cmd == char_cmd:
                                    display_char = sub_name
                                    break
                            if display_char != "None selected":
                                break
                        elif cmd == char_cmd:
                            display_char = name
                            break
                    if display_char != "None selected":
                        break
        self.character_label.configure(text=f"Character: {display_char}")

        # Godmode
        godmode_status = self.global_godmode_status.get()
        self.godmode_label.configure(text=f"Godmode: {godmode_status}")

        # Gauntlets
        left_gauntlet_status = "hidden" if self.global_left_gauntlet_status.get() else "Untouched"
        right_gauntlet_status = "hidden" if self.global_right_gauntlet_status.get() else "Untouched"
        self.left_gauntlet_label.configure(text=f"Left Gauntlet: {left_gauntlet_status}")
        self.right_gauntlet_label.configure(text=f"Right gauntlet: {right_gauntlet_status}")

        # Fable2 melee weapon
        melee_weapon_cmd = self.global_fable2_melee_weapon.get()
        display_melee = "None selected"
        if melee_weapon_cmd != "None selected" and "Melee" in weapons_data["Fable 2"]:
            for name, cmd in weapons_data["Fable 2"]["Melee"].items():
                if cmd == melee_weapon_cmd:
                    display_melee = name
                    break
        self.fable2_melee_label.configure(text=f"Fable 2 Melee Weapon: {display_melee}")

        # Fable2 ranged weapon
        ranged_weapon_cmd = self.global_fable2_ranged_weapon.get()
        display_ranged = "None selected"
        if ranged_weapon_cmd != "None selected" and "Ranged" in weapons_data["Fable 2"]:
            for name, cmd in weapons_data["Fable 2"]["Ranged"].items():
                if cmd == ranged_weapon_cmd:
                    display_ranged = name
                    break
        self.fable2_ranged_label.configure(text=f"Fable 2 Ranged Weapon: {display_ranged}")

        # Fable3 all weapons
        fable3_all_weapon_status = self.global_fable3_all_weapon_status.get()
        display_fable3_all = "inactive"
        if fable3_all_weapon_status == "active":
            display_fable3_all = "All weapons added"
        self.fable3_all_weapon_label.configure(text=f"Fable 3 all weapons: {display_fable3_all}")

        # Gold amount
        gold_amount = self.global_gold_amount.get()
        self.gold_amount_label.configure(text=f"Gold amount: {gold_amount}")

        # Teleport
        self.teleport_status_label.configure(text=f"Teleport target: {self.global_teleport_status.get()}")


        # teleport_cmd = self.global_teleport_status.get()
        # display_teleport = "None selected"

        # if teleport_cmd != "None selected":
        #     # Végigmegyünk a teleport célpontok struktúráján
        #     for region, locations in teleport_data.items():
        #         if isinstance(locations, dict):
        #             for location_name, location_cmd in locations.items():
        #                 if location_cmd == teleport_cmd:
        #                     display_teleport = location_name
        #                     break
        #             if display_teleport != "None selected":
        #                 break
        # self.teleport_status_label.configure(text=f"Teleport target: {display_teleport}")
