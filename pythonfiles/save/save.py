import os
import tkinter.filedialog as filedialog
import json
import threading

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
        self.active_timers = [] 

        # A "törölhetetlen" komment
        self.permanent_comment = "-- Fable 3 Menu Script Injection\n"

    def stop_all_timers(self):
        """Leállít minden futó háttérfolyamatot a bezáráskor."""
        for timer in self.active_timers:
            timer.cancel()
        self.active_timers.clear()

    def _clear_gui_and_file(self, file_path):
        """2 másodperc után üríti a fájlt (komment megmarad) és reseteli a GUI-t."""
        try:
            # Fájl ürítése, de a kommentet visszaírjuk
            if os.path.exists(file_path):
                with open(file_path, "w") as f:
                    f.write(self.permanent_comment)
            
            self.last_saved_content = self.permanent_comment.strip()
            
            # GUI Reset (One-shot elemek)
            self.app.global_selected_character_command.set("None selected")
            self.app.global_godmode_status.set("None")
            self.app.global_left_gauntlet_status.set(False)
            self.app.global_right_gauntlet_status.set(False)
            self.app.global_fable2_melee_weapon.set("None selected")
            self.app.global_fable2_ranged_weapon.set("None selected")
            self.app.global_fable3_all_weapon_status.set("inactive")
            self.app.global_selected_teleport_status.set("None selected")
            self.app.global_gold_amount.set("0")
            self.app.global_selected_secret_command.set("None selected")
            
        except Exception:
            pass

    def _get_save_file_path(self):
        """Lekérdezi az útvonalat és kiírja a konzolra hol keresi."""
        try:
            if os.path.exists(self.save_path_file):
                with open(self.save_path_file, "r") as f:
                    data = json.load(f)
                    path = data.get("save_path", "").strip()
                    if path and os.path.isfile(path):
                        return path
            
            # Ha idáig eljutunk, nincs meg a fájl vagy rossz az út
            print(f"DEBUG: 'path.json' NEM LÉTEZIK a következő helyen: {os.path.abspath(self.save_path_file)}")
        except Exception as e:
            print(f"DEBUG: Hiba a path.json olvasásakor: {e}")
        return None

    def _set_save_file_path(self, path):
        try:
            with open(self.save_path_file, "w") as f:
                json.dump({"save_path": path}, f)
        except Exception as e:
            print(f"ERROR: {e}")

    def handle_save_button_click(self, is_auto_save=False):
        current_save_file = self._get_save_file_path()
        if current_save_file is None:
            if is_auto_save: return # Automata mentésnél nem kérdezünk, ha nincs hova

            # Manuális kiválasztás (ha rányomsz a gombra vagy nincs útvonal)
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
        lines_to_write = [self.permanent_comment.strip()]

        # Adatok gyűjtése (Karakter, Godmode, Fegyverek, stb.)
        char_cmd = self.app.global_selected_character_command.get()
        if char_cmd != "None selected":
            if "Debug." in char_cmd: lines_to_write.append(char_cmd)
            else: lines_to_write.append(f"GraphicAppearanceMorph.SetCharacterRecord(QuestManager.HeroEntity, '{char_cmd}')")

        # Godmode
        godmode_status = self.app.global_godmode_status.get()
        if godmode_status == "ON": lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode ON"])
        elif godmode_status == "OFF": lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode OFF"])

        # Fegyverek
        if self.app.global_fable2_melee_weapon.get() != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{self.app.global_fable2_melee_weapon.get()}')")
        
        # Morphing
        if hasattr(self.app, 'global_morph_vars'):
            if self.app.global_reset_morphs.get():
                lines_to_write.append("Debug.SetPrimaryMesh(-1)")
                for var in self.app.global_morph_vars.values():
                    if var.get() != "None selected": lines_to_write.append(var.get())

        current_content = "\n".join(lines_to_write).strip()
        if current_content == self.last_saved_content:
            return 

        try:
            with open(file_path, "w") as f:
                f.write(current_content + "\n")
            
            self.last_saved_content = current_content
            print(f"Data successfully saved to '{file_path}'")

            # 4 másodperc múlva törlés indítása
            t = threading.Timer(4.0, self._clear_gui_and_file, args=[file_path])
            self.active_timers.append(t)
            t.start()
            self.active_timers = [t for t in self.active_timers if t.is_alive()]

        except Exception as e:
            print(f"Error during save: {e}")