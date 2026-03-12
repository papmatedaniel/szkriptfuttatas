import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.app_.important import weapons_data, characters_data, weapon_morphing_data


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
                 global_teleport_status,
                 global_morph_vars):

        # Alapértelmezett magasság (mint az eredetinél)
        self.base_height = 450
        self.expanded_height = 750
        
        super().__init__(master_window, "Current settings", width=500, height=self.base_height)
        
        if self.back_button:
            self.back_button.destroy() 

        self.grid_rowconfigure(0, weight=1) 
        self.grid_rowconfigure(1, weight=0) 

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
        self.global_morph_vars = global_morph_vars

        # Eredeti beállítások Label-jei (Row 1-9)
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

        # --- ÚJ: LENYITHATÓ RÉSZ ---
        self.is_morph_visible = False
        self.morph_button = customtkinter.CTkButton(self.content_frame, text="▼ Show Weapon Morphing", 
                                                   command=self.toggle_morph_visibility,
                                                   fg_color="gray25", hover_color="gray35")
        self.morph_button.grid(row=10, column=0, padx=20, pady=10, sticky="w")

        # Morphing label-ek (alapból nincsenek grid-elve)
        self.morph_labels = {}
        row_idx = 11
        for category in self.global_morph_vars.keys():
            lbl = customtkinter.CTkLabel(self.content_frame, text="")
            self.morph_labels[category] = lbl
            row_idx += 1

        self.content_frame.grid_rowconfigure(20, weight=1)

        # Traces
        vars_to_trace = [
            global_selected_character_command, global_godmode_status,
            global_left_gauntlet_status, global_right_gauntlet_status,
            global_fable2_melee_weapon, global_fable2_ranged_weapon,
            global_fable3_all_weapon_status, global_gold_amount,
            global_teleport_status
        ]
        for v in vars_to_trace:
            v.trace_add("write", self.update_display)
        
        for v in self.global_morph_vars.values():
            v.trace_add("write", self.update_display)

        self.update_display()

    def toggle_morph_visibility(self):
        """Kezeli a morphing adatok megjelenítését/elrejtését és az ablak átméretezését."""
        if not self.is_morph_visible:
            # Megjelenítés
            self.is_morph_visible = True
            self.morph_button.configure(text="▲ Hide Weapon Morphing")
            self.geometry(f"500x{self.expanded_height}")
            
            row_idx = 11
            for lbl in self.morph_labels.values():
                lbl.grid(row=row_idx, column=0, padx=20, pady=2, sticky="w")
                row_idx += 1
        else:
            # Elrejtés
            self.is_morph_visible = False
            self.morph_button.configure(text="▼ Show Weapon Morphing")
            self.geometry(f"500x{self.base_height}")
            
            for lbl in self.morph_labels.values():
                lbl.grid_forget()
        
        self.update_display()

    def update_display(self, *args):
        if not self.winfo_exists(): return

        # Karakter keresés (eredeti logika)
        char_cmd = self.global_selected_character_command.get()
        display_char = "None selected"
        if char_cmd != "None selected":
            for category, sub_data in characters_data.items():
                if isinstance(sub_data, dict):
                    for name, cmd in sub_data.items():
                        if isinstance(cmd, dict):
                            for sub_name, sub_cmd in cmd.items():
                                if sub_cmd == char_cmd:
                                    display_char = sub_name
                                    break
                        elif cmd == char_cmd:
                            display_char = name
                            break
                    if display_char != "None selected": break
        
        self.character_label.configure(text=f"Character: {display_char}")
        self.godmode_label.configure(text=f"Godmode: {self.global_godmode_status.get()}")
        
        left_gauntlet_status = "hidden" if self.global_left_gauntlet_status.get() else "Untouched"
        right_gauntlet_status = "hidden" if self.global_right_gauntlet_status.get() else "Untouched"
        self.left_gauntlet_label.configure(text=f"Left Gauntlet: {left_gauntlet_status}")
        self.right_gauntlet_label.configure(text=f"Right gauntlet: {right_gauntlet_status}")

        # Fegyverek (eredeti logika)
        melee_cmd = self.global_fable2_melee_weapon.get()
        display_melee = "None selected"
        if melee_cmd != "None selected" and "Melee" in weapons_data["Fable 2"]:
            for name, cmd in weapons_data["Fable 2"]["Melee"].items():
                if cmd == melee_cmd:
                    display_melee = name
                    break
        self.fable2_melee_label.configure(text=f"Fable 2 Melee Weapon: {display_melee}")

        ranged_cmd = self.global_fable2_ranged_weapon.get()
        display_ranged = "None selected"
        if ranged_cmd != "None selected" and "Ranged" in weapons_data["Fable 2"]:
            for name, cmd in weapons_data["Fable 2"]["Ranged"].items():
                if cmd == ranged_cmd:
                    display_ranged = name
                    break
        self.fable2_ranged_label.configure(text=f"Fable 2 Ranged Weapon: {display_ranged}")

        f3_all = "All weapons added" if self.global_fable3_all_weapon_status.get() == "active" else "inactive"
        self.fable3_all_weapon_label.configure(text=f"Fable 3 all weapons: {f3_all}")

        self.gold_amount_label.configure(text=f"Gold amount: {self.global_gold_amount.get()}")
        self.teleport_status_label.configure(text=f"Teleport target: {self.global_teleport_status.get()}")

        # Morph adatok frissítése (csak ha láthatóak, vagy ha követni akarjuk a változást)
        for category, var in self.global_morph_vars.items():
            current_val = var.get()
            display_val = "None selected"
            if current_val != "None selected":
                category_data = weapon_morphing_data.get(category, {})
                for name, cmd in category_data.items():
                    if cmd == current_val:
                        display_val = name
                        break
            self.morph_labels[category].configure(text=f"{category}: {display_val}")