from pythonfiles.app_.generic_root_window import GenericRootWindow
from pythonfiles.secret_settings.secret_selection import SecretSelectionWindow

class SecretRootWindow(GenericRootWindow):
    """
    Dinamikus titkos menü, amely kezeli a mélyebb JSON struktúrát is.
    """
    def __init__(self, master_window, secret_data, global_secret_command, title="Secret Menu"):
        self.secret_data = secret_data
        self.global_secret_command = global_secret_command

        window_map = {}
        for key, value in self.secret_data.items():
            # Megnézzük, hogy a kategória alatt újabb szótár van-e (pl. Creatures -> Hobbes)
            # Ha az első elem is szótár, akkor rekurzív RootWindow kell
            first_val = next(iter(value.values())) if isinstance(value, dict) and value else None
            
            if isinstance(first_val, dict):
                window_map[key] = {
                    "class": SecretRootWindow,
                    # A 'category_data' és 'self' kulcsszavakat a GenericRootWindow kezeli
                    "constructor_args": ['self', 'category_data', 'global_secret_command'],
                    "sync_radio": False
                }
            else:
                window_map[key] = {
                    "class": SecretSelectionWindow,
                    # A 'category_name' és 'category_data' itt is automatikusan kitöltődik
                    "constructor_args": ['self', 'category_name', 'category_data', 'global_secret_command'],
                    "sync_radio": True
                }

        super().__init__(
            master_window=master_window,
            title=title,
            data=secret_data,
            window_map=window_map,
            deactivate_button_command=self.deactivate_all_secrets,
            label_text="Select a category"
        )

        self.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def on_closing(self):
        """Jelezzük a főablaknak, hogy ez az ablak már nem létezik."""
        self.master_window.secret_window = None 
        self.destroy()

    def deactivate_all_secrets(self):
        """Minden kiválasztás törlése."""
        self.global_secret_command.set("None selected")
        print("Secret selection cleared.")
        
        # Frissítjük a gyerekablakokat, ha nyitva vannak
        for window_instance in self.child_windows.values():
            if hasattr(window_instance, 'sync_radio_buttons') and window_instance.winfo_exists():
                window_instance.sync_radio_buttons()