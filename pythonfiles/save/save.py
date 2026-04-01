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

        # ÚJ: A fix komment, ami soha nem törlődik
        self.permanent_comment = "--Fable 3 Menu created by papmatedaniel & NorbiRobin--"

    def stop_all_timers(self):
        """
        Leállít minden futó háttérfolyamatot.
        """
        for timer in self.active_timers:
            timer.cancel()
        self.active_timers.clear()
        print("DEBUG: Minden futó SaveHandler időzítő leállítva.")

    def _clear_gui_and_file(self, file_path):
        """
        2 másodperc után alaphelyzetbe állítja a GUI-t, a fájlt pedig 
        kiüríti úgy, hogy CSAK a permanent_comment marad benne.
        """
        try:
            # 1. Fájl ürítése (de a kommentet benne hagyjuk)
            if os.path.exists(file_path):
                with open(file_path, "w") as f:
                    f.write(self.permanent_comment)
            
            # A last_saved_content-et a kommentre állítjuk, hogy az automata mentés 
            # tudja: a fájl jelenleg "üres" állapotban van
            self.last_saved_content = self.permanent_comment.strip()
            
            # 2. GUI RESETELÉSE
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

            print(f"DEBUG: Fájl ürítve (komment megtartva) és GUI reset kész: {file_path}")
            
        except Exception:
            pass

    def _get_save_file_path(self):
        try:
            if os.path.exists(self.save_path_file):
                with open(self.save_path_file, "r") as f:
                    data = json.load(f)
                    path = data.get("save_path", "").strip()
                    if path and os.path.isfile(path):
                        return path
        except Exception:
            return None
        return None

    def _set_save_file_path(self, path):
        try:
            with open(self.save_path_file, "w") as f:
                json.dump({"save_path": path}, f)
        except Exception as e:
            print(f"ERROR az útvonal mentésekor: {e}")

    def handle_save_button_click(self, is_auto_save=False):
        current_save_file = self._get_save_file_path()
        if current_save_file is None:
            if is_auto_save: return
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
        # A listát a permanent_comment-tel indítjuk
        lines_to_write = [self.permanent_comment.strip()]

        # Karakter (One-shot)
        char_cmd = self.app.global_selected_character_command.get()
        if char_cmd != "None selected":
            if "Debug." in char_cmd: lines_to_write.append(char_cmd)
            else: lines_to_write.append(f"GraphicAppearanceMorph.SetCharacterRecord(QuestManager.HeroEntity, '{char_cmd}')")

        # Godmode (One-shot)
        godmode_status = self.app.global_godmode_status.get()
        if godmode_status == "ON":
            lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode ON"])
        elif godmode_status == "OFF":
            lines_to_write.append(self.characters_data["Main"]["Godmode"]["Godmode OFF"])

        # Gauntlets (One-shot)
        if self.app.global_left_gauntlet_status.get():
            lines_to_write.append(self.characters_data["Main"]["Gauntlets"]["Hide left gauntlet"])
        if self.app.global_right_gauntlet_status.get():
            lines_to_write.append(self.characters_data["Main"]["Gauntlets"]["Hide right gauntlet"])

        # Fegyverek & Gold (One-shot)
        melee_cmd = self.app.global_fable2_melee_weapon.get()
        if melee_cmd != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{melee_cmd}')")

        ranged_cmd = self.app.global_fable2_ranged_weapon.get()
        if ranged_cmd != "None selected":
            lines_to_write.append(f"Debug.GiveHeroWeapon('{ranged_cmd}')")

        if self.app.global_fable3_all_weapon_status.get() == "active":
            lines_to_write.append(self.weapons_data["Fable 3"]["Give all weapons"])

        gold_amount = self.app.global_gold_amount.get()
        if gold_amount != "0" and gold_amount.isdigit():
            lines_to_write.append(f"Money.Add(GetLocalHero(), {gold_amount}, 2)")

        # Teleport (One-shot)
        tele_cmd = self.app.global_selected_teleport_status.get()
        if tele_cmd != "None selected":
            tsc1, tsc2 = tele_cmd.split("\\")
            lines_to_write.append(fr"Debug.LoadLevel('Fable3', '{tsc1}\\{tsc2}', '')")

        # Secret Menu (One-shot)
        secret_cmd = self.app.global_selected_secret_command.get()
        if secret_cmd != "None selected":
            lines_to_write.append(f"Debug.ChangePlayerEntity('{secret_cmd}')")

        # Weapon Morphing
        if hasattr(self.app, 'global_morph_vars'):
            if self.app.global_reset_morphs.get():
                lines_to_write.append("Debug.SetPrimaryMesh(-1)")
                for var in self.app.global_morph_vars.values():
                    morph_val = var.get()
                    if morph_val != "None selected":
                        lines_to_write.append(morph_val)

        # Tartalom ellenőrzése
        current_content = "\n".join(lines_to_write).strip()
        
        # Ha csak a komment van benne (és az egyezik az előző állapottal), nem mentünk
        if current_content == self.last_saved_content:
            return 

        # Mentés végrehajtása
        temp_path = file_path + ".tmp"
        try:
            with open(temp_path, "w") as f:
                f.write(current_content + "\n")
                f.flush()
                os.fsync(f.fileno())
            os.replace(temp_path, file_path)
            self.last_saved_content = current_content
            
            # Időzített törlés indítása
            t = threading.Timer(2.0, self._clear_gui_and_file, args=[file_path])
            self.active_timers.append(t)
            t.start()
            
            self.active_timers = [t for t in self.active_timers if t.is_alive()]
            print(f"Data successfully saved to '{file_path}'")

        except Exception as e:
            print(f"Error during save: {e}")