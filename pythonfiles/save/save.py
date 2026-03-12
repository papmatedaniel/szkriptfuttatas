import os
import tkinter.filedialog as filedialog
import json

class SaveHandler:
    """
    Handles saving the application settings to a file.
    Manages the save file path storage in 'path.json' and writes Lua commands.
    """
    def __init__(self, app_instance, weapons_data, characters_data, teleport_data, secret_data):
        self.app = app_instance
        self.weapons_data = weapons_data
        self.characters_data = characters_data
        self.teleport_data = teleport_data
        self.secret_data = secret_data
        
        self.save_path_file = "path.json"
        self.last_saved_content = None 

    def _get_save_file_path(self):
        """
        Biztonságos útvonal lekérdezés try-except blokkal.
        """
        try:
            if os.path.exists(self.save_path_file):
                with open(self.save_path_file, "r") as f:
                    data = json.load(f)
                    path = data.get("save_path", "").strip()
                    if path and os.path.isfile(path):
                        return path
        except Exception as e:
            print(f"WARNING: Nem sikerült beolvasni a mentési útvonalat: {e}")
            return None
            
        return None

    def _set_save_file_path(self, path):
        try:
            with open(self.save_path_file, "w") as f:
                json.dump({"save_path": path}, f)
        except Exception as e:
            print(f"ERROR: Hiba a mentési útvonal mentésekor: {e}")

    def handle_save_button_click(self, is_auto_save=False):
        """
        Mentés kezelése.
        :param is_auto_save: Ha True, akkor NEM nyitunk fájlválasztót, ha nincs fájl.
        """
        current_save_file = self._get_save_file_path()

        if current_save_file is None:
            if is_auto_save:
                return

            file_path = filedialog.asksaveasfilename(
                defaultextension=".lua",
                filetypes=[("Lua files", "*.lua")],
                title="Choose save path"
            )
            if not file_path: return
            self._set_save_file_path(file_path)
            current_save_file = file_path
        
        self._save_data_to_file(current_save_file)

    def _save_data_to_file(self, file_path):
        lines_to_write = []

        # Karakter
        char_cmd = self.app.global_selected_character_command.get()
        if char_cmd != "None selected":
            if "Debug." in char_cmd:
                lines_to_write.append(char_cmd)
            else:
                lines_to_write.append(f"GraphicAppearanceMorph.SetCharacterRecord(QuestManager.HeroEntity, '{char_cmd}')")

        # Godmode & Gauntlets
        godmode_status = self.app.global_godmode_status.get()
        if godmode_status == "ON":
            lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode ON"])
        elif godmode_status == "OFF":
            lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode OFF"])

        if self.app.global_left_gauntlet_status.get():
            lines_to_write.append(self.characters_data["Main"]["Gauntlets"]["Hide left gauntlet"])
        if self.app.global_right_gauntlet_status.get():
            lines_to_write.append(self.characters_data["Main"]["Gauntlets"]["Hide right gauntlet"])

        # Fegyverek & Gold
        melee_weapon_cmd = self.app.global_fable2_melee_weapon.get()
        if melee_weapon_cmd != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{melee_weapon_cmd}')")

        ranged_weapon_cmd = self.app.global_fable2_ranged_weapon.get()
        if ranged_weapon_cmd != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{ranged_weapon_cmd}')")

        if self.app.global_fable3_all_weapon_status.get() == "active":
            lines_to_write.append(self.weapons_data["Fable 3"]["Give all weapons"])

        gold_amount = self.app.global_gold_amount.get()
        if gold_amount != "0" and gold_amount.isdigit():
            lines_to_write.append(f"Money.Add(GetLocalHero(), {gold_amount}, 2)")

        # Teleport
        teleport_status_command = self.app.global_selected_teleport_status.get()
        if teleport_status_command != "None selected":
            tsc1, tsc2 = teleport_status_command.split("\\")
            lines_to_write.append(fr"Debug.LoadLevel('Fable3', '{tsc1}\\{tsc2}', '')")

        # Secret Menu
        secret_cmd = self.app.global_selected_secret_command.get()
        if secret_cmd != "None selected":
            lines_to_write.append(f"Debug.ChangePlayerEntity('{secret_cmd}')")

        # ÚJ RÉSZ: Weapon Morphing
        # Végigmegyünk a szótárban tárolt összes StringVar-on
        if hasattr(self.app, 'global_morph_vars'):
            # Csak akkor foglalkozunk a morphokkal, ha a checkbox be van pipálva
            if self.app.global_reset_morphs.get():
                # 1. Először beírjuk a reset parancsot
                lines_to_write.append("Debug.SetPrimaryMesh(-1)")
                
                # 2. Utána beírjuk az összes többi választott morph parancsot
                for var in self.app.global_morph_vars.values():
                    morph_cmd = var.get()
                    if morph_cmd != "None selected":
                        lines_to_write.append(morph_cmd)
            # Ha nincs bepipálva (False), az 'else' ág hiánya miatt semmi sem kerül a lines_to_write listába

        # Change Detection
        current_content = "\n".join(lines_to_write)
        if current_content == self.last_saved_content:
            return 

        # Atomic Save
        temp_path = file_path + ".tmp"
        try:
            with open(temp_path, "w") as f:
                f.write(current_content + "\n")
                f.flush()
                os.fsync(f.fileno())
            
            os.replace(temp_path, file_path)
            self.last_saved_content = current_content
            print(f"Data successfully saved (atomically) to '{file_path}'")
        except Exception as e:
            print(f"Error while saving: {e}")
            if os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except:
                    pass