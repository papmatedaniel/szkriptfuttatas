import customtkinter
import ctypes
import os
from pythonfiles.app_.resource_util import get_resource_path
from pythonfiles.app_.basenav_window import SimpleInfoPage
from pythonfiles.gold.gold import GoldWindow
from pythonfiles.save.save import SaveHandler
from pythonfiles.show.show import ShowSettingsWindow
from pythonfiles.weapons.weapons_root import WeaponRootWindow
from pythonfiles.character.character_root import CharacterRootWindow
# ÚJ: Hozzáadva a weapon_morphing_data importja
from pythonfiles.app_.important import weapons_data, characters_data, teleport_data, secret_settings_data, weapon_morphing_data
from pythonfiles.teleport.teleport_root import TeleportRootWindow
from pythonfiles.secret_settings.secret_menu_root import SecretRootWindow
# ÚJ: Az új weapon morphing root ablak importálása
from pythonfiles.weapon_morphing.weapon_morphing_root import WeaponMorphingRootWindow


try:
    myappid = 'fable3.menu.v1' 
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
except Exception:
    pass

class App(customtkinter.CTk):
    """
    The main application class that handles the main window and navigation.
    """
    
    # ÚJ: Automatikus mentés intervalluma millisecondben (2 másodperc)
    AUTO_SAVE_INTERVAL_MS = 2000 
    
    def __init__(self):
        super().__init__()

        self.title("Fable 3 Menu")
        icon_path = get_resource_path('assets/icon.ico')
        try:
            # Ez állítja be az ablak sarkában és a tálcán megjelenő ikont
            self.iconbitmap(icon_path)
        except Exception as e:
            print(f"Ikon betöltési hiba: {e}")

        cursor_path = get_resource_path('assets/my_cursor.cur')
        try:
            # Windows alatt a @ jellel kell kezdeni az útvonalat saját fájlnál
            self.configure(cursor=f"@{cursor_path}")
        except Exception as e:
            print(f"Nem sikerült betölteni az egyedi kurzort: {e}")
            
        app_width = 400
        app_height = 580 # Megnövelt méret az új címkének
        # Set window position to the center of the screen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width / 2) - (app_width / 2)
        y = (screen_height / 2) - (app_height / 2)
        
        # ÚJ: Eltároljuk a közös pozíciót a későbbi ablakok számára
        self.shared_position = f"+{int(x)}+{int(y)}"
        self.geometry(f"{app_width}x{app_height}{self.shared_position}")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Global variables for storing settings
        self.global_selected_character_command = customtkinter.StringVar(value="None selected")
        self.global_godmode_status = customtkinter.StringVar(value="OFF")
        self.global_left_gauntlet_status = customtkinter.BooleanVar(value=False)
        self.global_right_gauntlet_status = customtkinter.BooleanVar(value=False)
        self.global_fable2_melee_weapon = customtkinter.StringVar(value="None selected")
        self.global_fable2_ranged_weapon = customtkinter.StringVar(value="None selected")
        self.global_fable3_all_weapon_status = customtkinter.StringVar(value="inactive")
        self.global_selected_teleport_status = customtkinter.StringVar(value="None selected")
        self.global_gold_amount = customtkinter.StringVar(value="0")
        self.global_selected_secret_command = customtkinter.StringVar(value="None selected")
        
        # ÚJ: Weapon Morphing globális változók szótára
        self.global_morph_vars = {
            "Weapon Type": customtkinter.StringVar(value="None selected"),
            "Primary Style": customtkinter.StringVar(value="None selected"),
            "Hilt Style": customtkinter.StringVar(value="None selected"),
            "Primary Colour": customtkinter.StringVar(value="None selected"),
            "Secondary Colour": customtkinter.StringVar(value="None selected"),
            "Particle Effect": customtkinter.StringVar(value="None selected"),
            "Weapon Size": customtkinter.StringVar(value="None selected")
        }


        # Main frame containing buttons
        self.main_frame = customtkinter.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=0, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        # 7 buttons + 3 label/spacer + Auto-save
        self.main_frame.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9), weight=1)

        self.label = customtkinter.CTkLabel(self.main_frame, text="Fable 3 Menu", font=customtkinter.CTkFont(size=20, weight="bold"))
        self.label.grid(row=0, column=0, padx=20, pady=20)
        self.label.bind("<Button-1>", self.secret_callback) # Bal klikk esemény bekötése

        # Buttons to open different windows (Main Menu)
        self.button_characters = customtkinter.CTkButton(self.main_frame, text="Character", command=lambda: self.show_window("Characters"))
        self.button_characters.grid(row=1, column=0, padx=20, pady=10)

        self.button_weapons = customtkinter.CTkButton(self.main_frame, text="Weapons", command=lambda: self.show_window("Weapons"))
        self.button_weapons.grid(row=2, column=0, padx=20, pady=10)

        self.button_weapon_morphing = customtkinter.CTkButton(self.main_frame, text="Weapon Morphing", command=lambda: self.show_window("Weapon Morphing"))
        self.button_weapon_morphing.grid(row=3, column=0, padx=20, pady=10)

        
        self.button_teleport = customtkinter.CTkButton(self.main_frame, text="Teleport", command=lambda: self.show_window("Teleport"))
        self.button_teleport.grid(row=4, column=0, padx=20, pady=10)

        self.button_gold = customtkinter.CTkButton(self.main_frame, text="Gold", command=lambda: self.show_window("Gold"))
        self.button_gold.grid(row=5, column=0, padx=20, pady=10)
        
        # "Show Settings" button
        # self.button_show_settings = customtkinter.CTkButton(self.main_frame, text="Show current settings", command=lambda: self.show_window("Show Settings"))
        # self.button_show_settings.grid(row=6, column=0, padx=20, pady=10)

        # Initialize SaveHandler
        self.save_handler = SaveHandler(self, weapons_data, characters_data, teleport_data, secret_settings_data)
        
        # Manuális "Save" gomb (átnevezve az egyértelműség kedvéért)
        # JAVÍTÁS: A manuális mentésnél jelezzük, hogy ez NEM automata (is_auto_save=False alapértelmezett)
        # self.button_save = customtkinter.CTkButton(self.main_frame, text="Save Now (Manual)", command=lambda: self.save_handler.handle_save_button_click(is_auto_save=False))
        # self.button_save.grid(row=7, column=0, padx=20, pady=5)
        
        # ÚJ: Auto-save státusz címke
        self.auto_save_label = customtkinter.CTkLabel(self.main_frame, 
                                                    text=f"Auto-saving every {self.AUTO_SAVE_INTERVAL_MS // 1000} seconds.", 
                                                    font=customtkinter.CTkFont(size=10, slant="italic"))
        self.auto_save_label.grid(row=6, column=0, padx=20, pady=(0, 5))
        
        # Status label for App messages
        self.status_label = customtkinter.CTkLabel(self.main_frame, text="", font=customtkinter.CTkFont(size=12))
        self.status_label.grid(row=7, column=0, padx=20, pady=(5, 10), sticky="s")

        # A global_morph_vars szótár mellé/fölé:
        self.global_reset_morphs = customtkinter.BooleanVar(value=False)

        # ÚJ: Elindítjuk az automatikus mentési ciklust
        self._auto_save_loop()


        # References to secondary windows
        self.characters_window = None
        self.weapons_window = None
        self.weapon_morphing_window = None
        self.gold_window = None
        self.teleport_window = None
        self.show_settings_window = None
        self.secret_window = None

        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def on_closing(self):
        self.save_handler.stop_all_timers()
        if hasattr(self, '_auto_save_id'):
            self.after_cancel(self._auto_save_id)
        self.destroy()
        # Ez a sor fogja garantáltan lelőni a terminálban lógó folyamatot:
        os._exit(0)

    def _auto_save_loop(self):
            """
            Automatikus mentési ciklus. 
            Meghívja a mentési funkciót, majd ütemezi a következő futtatást.
            """
            # A mentési logika hívása (is_auto_save=True, hogy ne ugorjon fel ablak hiba esetén)
            self.save_handler.handle_save_button_click(is_auto_save=True)
            
            # ÚJ: Elmentjük az időzítő ID-ját a self._auto_save_id változóba
            self._auto_save_id = self.after(self.AUTO_SAVE_INTERVAL_MS, self._auto_save_loop)
            
    def update_shared_position(self, current_window):
        """
        Kimenti a megadott ablak aktuális pozícióját a közös változóba.
        """
        current_geom = current_window.geometry()
        if "+" in current_geom:
            # Csak a "+X+Y" részt vágjuk ki és mentjük el
            self.shared_position = "+" + current_geom.split("+", 1)[1]
        
    def show_window(self, window_name):
        """
        Displays a given secondary window.
        The main window does not disappear when the "Show Settings" window is opened.
        """
        self.status_label.configure(text="") # Clear previous status message

        # ÚJ: Mentsük le a Főablak pozícióját mielőtt eltüntetjük vagy újat nyitunk
        if self.winfo_viewable():
            self.update_shared_position(self)

        # app.py-ban a show_window metódus belsejében:
        if window_name == "Show Settings":
            # When the "Show Settings" window is opened, the main window does not disappear
            if self.show_settings_window is None or not self.show_settings_window.winfo_exists():
                self.show_settings_window = ShowSettingsWindow(self, 
                                                            self.global_selected_character_command,
                                                            self.global_godmode_status,
                                                            self.global_left_gauntlet_status,
                                                            self.global_right_gauntlet_status,
                                                            self.global_fable2_melee_weapon,
                                                            self.global_fable2_ranged_weapon,
                                                            self.global_fable3_all_weapon_status,
                                                            self.global_gold_amount,
                                                            self.global_selected_teleport_status, # JAVÍTVA: status helyett selected_teleport_status
                                                            self.global_morph_vars)

            # Megjelenítés előtt beállítjuk a közös pozíciót
            self.show_settings_window.geometry(self.shared_position)
            self.show_settings_window.deiconify()
            self.show_settings_window.lift()
            self.show_settings_window.focus()

        else:
            # When other windows are opened, hide the main window
            self.withdraw()
            if window_name == "Characters":
                if self.characters_window is None or not self.characters_window.winfo_exists():
                    self.characters_window = CharacterRootWindow(self, characters_data, self.global_selected_character_command,
                                                               self.global_godmode_status, self.global_left_gauntlet_status, self.global_right_gauntlet_status)
                self.characters_window.geometry(self.shared_position)
                self.characters_window.deiconify()
            elif window_name == "Weapons":
                if self.weapons_window is None or not self.weapons_window.winfo_exists():
                    self.weapons_window = WeaponRootWindow(self, weapons_data,
                                                             self.global_fable2_melee_weapon, self.global_fable2_ranged_weapon,
                                                             self.global_fable3_all_weapon_status)
                self.weapons_window.geometry(self.shared_position)
                self.weapons_window.deiconify()
            elif window_name == "Weapon Morphing":
                if self.weapon_morphing_window is None or not self.weapon_morphing_window.winfo_exists():
                    # ÚJ: SimpleInfoPage helyett a megírt WeaponMorphingRootWindow-t hívjuk meg
                    self.weapon_morphing_window = WeaponMorphingRootWindow(self, weapon_morphing_data, self.global_morph_vars)
                self.weapon_morphing_window.geometry(self.shared_position)
                self.weapon_morphing_window.deiconify()
            elif window_name == "Teleport":
                if self.teleport_window is None or not self.teleport_window.winfo_exists():
                    self.teleport_window = TeleportRootWindow(self, teleport_data, self.global_selected_teleport_status)
                self.teleport_window.geometry(self.shared_position)
                self.teleport_window.deiconify()
            elif window_name == "Gold":
                if self.gold_window is None or not self.gold_window.winfo_exists():
                    self.gold_window = GoldWindow(self, "Gold settings", self.global_gold_amount)
                self.gold_window.geometry(self.shared_position)
                self.gold_window.deiconify()


    def show_main_window(self):
        """
        Displays the main window and hides all secondary windows (if they exist).
        """
        # Megjelenítés előtt a főablakra is ráhúzzuk az utolsó ismert közös pozíciót
        self.geometry(self.shared_position)
        self.deiconify() # Display the main window
        # Hide all other secondary windows, unless it's the Show Settings window
        if self.characters_window and self.characters_window.winfo_exists(): 
            self.characters_window.withdraw()
        if self.weapons_window and self.weapons_window.winfo_exists(): 
            self.weapons_window.withdraw()
        if self.weapon_morphing_window and self.weapon_morphing_window.winfo_exists(): 
            self.weapon_morphing_window.withdraw()
        if self.teleport_window and self.teleport_window.winfo_exists(): 
            self.teleport_window.withdraw()
        if self.gold_window and self.gold_window.winfo_exists(): 
            self.gold_window.withdraw()
        # The show_settings_window does not automatically hide, the user closes it manually
        if self.secret_window and self.secret_window.winfo_exists():
            self.secret_window.withdraw()


    def secret_callback(self, event):
            """Ez a függvény fut le, ha a Fable 3 feliratra kattintasz."""
            print("Titkos menü aktiválva!")
            self.status_label.configure(text="Secret settings unlocked!", text_color="red")

            # Mentés elrejtés előtt
            if self.winfo_viewable():
                self.update_shared_position(self)

            # Ha még nincs létrehozva az ablak, vagy bezárták (nem létezik)
            if self.secret_window is None or not self.secret_window.winfo_exists():
                self.secret_window = SecretRootWindow(
                    master_window=self, 
                    secret_data=secret_settings_data, 
                    global_secret_command=self.global_selected_secret_command
                )
            
            # Pozíció szinkronizálása és megjelenítés
            self.secret_window.geometry(self.shared_position)
            self.secret_window.deiconify()
            self.secret_window.lift() # Az ablakok tetejére hozza
            self.secret_window.focus() # Fókuszt ad neki

    def _reset_settings_window_priority(self):
            """
            Kikapcsolja a 'topmost' állapotot a Show Settings ablakon, 
            majd nagyon rövid időre kényszeríti a főablakot a fókuszba,
            hogy helyreállítsa az OS fókuszkezelését.
            """
            if self.show_settings_window is not None:
                # 1. Elveszi az erőszakos prioritást a Show Settings ablakról.
                self.show_settings_window.attributes("-topmost", False)
            
            # 2. Nagyon rövid időre (1 ms) megpróbálja felemelni a FŐ ABLAKOT.
            #    Ez a mikroművelet felszabadítja a fókusz-blokkot.
            self.after(1, self.lift)
            self.after(1, self.focus_force)


if __name__ == "__main__":
    app = App()
    app.mainloop()