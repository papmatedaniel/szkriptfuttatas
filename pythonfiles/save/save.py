import os
import tkinter.filedialog as filedialog
import json
# A további modulok importálására nincs szükség, mivel az adatok az __init__ metóduson keresztül érkeznek.

class SaveHandler:
    """
    Handles saving the application settings to a file.
    Manages the save file path storage in 'path.json' and writes Lua commands.
    """
    def __init__(self, app_instance, weapons_data, characters_data, teleport_data):
        self.app = app_instance
        self.weapons_data = weapons_data
        self.characters_data = characters_data
        self.teleport_data = teleport_data
        
        # JAVÍTVA: Az útvonal csak 'path.json' lett, hogy a fájl a futtatható EXE mellé mentődjön (így írható).
        self.save_path_file = "path.json" # JSON file to store the chosen save path

    def _get_save_file_path(self):
        """
        Determines the target save file path from JSON.
        Returns the path if found and valid, otherwise None.
        """
        # Megpróbáljuk beolvasni a 'path.json' fájlt a program futtatási mappájából
        if os.path.exists(self.save_path_file):
            try:
                with open(self.save_path_file, "r") as f:
                    data = json.load(f)
                    path = data.get("save_path", "").strip()
                    # Ellenőrizzük, hogy a mentési útvonal létezik-e még
                    if path and os.path.isfile(path):
                        return path
            except Exception as e:
                # Kezeljük a JSON hibát vagy egyéb beolvasási hibát
                print(f"ERROR: Hiba a {self.save_path_file} beolvasásakor: {e}")
                pass # Folytassuk, mintha a fájl nem létezne
        return None

    def _set_save_file_path(self, path):
        """
        Saves the chosen save file path to path.json.
        """
        # Mentjük az útvonalat a 'path.json' fájlba a program mappájában
        try:
            with open(self.save_path_file, "w") as f:
                json.dump({"save_path": path}, f)
            print(f"INFO: Mentési útvonal ({path}) elmentve a(z) {self.save_path_file} fájlba.")
        except Exception as e:
            print(f"ERROR: Hiba a mentési útvonal mentésekor ({self.save_path_file}): {e}")

    def handle_save_button_click(self):
        """
        Callback for the save button. Prompts for a file if needed, then saves data.
        """
        current_save_file = self._get_save_file_path()

        if current_save_file is None:
            # File path not found or empty, ask user to select a new one
            file_path = filedialog.asksaveasfilename(
                defaultextension=".lua",
                filetypes=[("Lua files", "*.lua")],
                title="Choose save path"
            )
            if not file_path: # User cancelled the dialog
                print("Save cancelled.")
                # self.app.status_label.configure(text="Save cancelled.", text_color="orange") 
                return

            self._set_save_file_path(file_path) # Save the newly chosen path
            current_save_file = file_path
        
        # Now save the data to the determined file path
        self._save_data_to_file(current_save_file)

    def _save_data_to_file(self, file_path):
        """
        Saves the current settings (commands) to the specified file.
        Clears existing content and writes new lines based on global states.
        """
        lines_to_write = []

        # Karakter (Character)
        char_cmd = self.app.global_selected_character_command.get()
        if char_cmd != "None selected":
            # Find the actual command string in characters_data
            found_cmd = None
            for category_data in self.characters_data.values():
                if isinstance(category_data, dict):
                    for item_name, item_value in category_data.items():
                        if isinstance(item_value, dict): # For nested categories like Creatures
                            for sub_item_name, sub_item_value in item_value.items():
                                if sub_item_value == char_cmd:
                                    found_cmd = sub_item_value
                                    break
                            if found_cmd: 
                                break
                        elif item_value == char_cmd:
                            found_cmd = item_value
                            break
                    if found_cmd: 
                        break
            if found_cmd:
                lines_to_write.append(f"GraphicAppearanceMorph.SetCharacterRecord(QuestManager.HeroEntity, '{found_cmd}')")


        # Godmode
        godmode_status = self.app.global_godmode_status.get()
        if godmode_status == "ON":
            lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode ON"])
        elif godmode_status == "OFF":
            lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode OFF"])


        # Gauntlets
        if self.app.global_left_gauntlet_status.get():
            lines_to_write.append(self.characters_data["Main"]["Gauntlets"]["Hide left gauntlet"])
        if self.app.global_right_gauntlet_status.get():
            lines_to_write.append(self.characters_data["Main"]["Gauntlets"]["Hide right gauntlet"])

        # Fable2 melee weapon
        melee_weapon_cmd = self.app.global_fable2_melee_weapon.get()
        if melee_weapon_cmd != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{melee_weapon_cmd}')")

        # Fable2 ranged weapon
        ranged_weapon_cmd = self.app.global_fable2_ranged_weapon.get()
        if ranged_weapon_cmd != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{ranged_weapon_cmd}')")

        # Fable3 all weapons
        fable3_all_weapon_status = self.app.global_fable3_all_weapon_status.get()
        if fable3_all_weapon_status == "active":
            lines_to_write.append(self.weapons_data["Fable 3"]["Give all weapons"])

        # Gold amount
        gold_amount = self.app.global_gold_amount.get()
        if gold_amount != "0" and gold_amount.isdigit(): # Ensure it's a valid number
            lines_to_write.append(f"Money.Add(GetLocalHero(), {gold_amount}, 2)")

        # Teleport
        teleport_status_command = self.app.global_selected_teleport_status.get()
        if teleport_status_command != "None selected":
            tsc1, tsc2 = teleport_status_command.split("\\")
            lines_to_write.append(f"Debug.LoadLevel('Fable3', '{tsc1}\\\{tsc2}', '')")


        try:
            with open(file_path, "w") as f:
                for line in lines_to_write:
                    f.write(line + "\n")
            print(f"Data successfully saved to '{file_path}' file.")
            # self.app.status_label.configure(text_color="green", text=f"Data saved: {os.path.basename(file_path)}")
        except Exception as e:
            print(f"Error while saving: {e}")
            # self.app.status_label.configure(text_color="red", text=f"Saving error: {e}")
