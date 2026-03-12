import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from typing import Dict, Any, Type, List

# A type alias for clarity
WindowClass = Type[customtkinter.CTkToplevel]

class GenericRootWindow(BaseNavWindow):
    """
    A generic root window class that handles the creation of category buttons
    and displays the corresponding child windows based on a configuration map.
    This class abstracts the common logic found in TeleportRootWindow, CharacterRootWindow,
    and WeaponRootWindow, making them cleaner and more maintainable.
    """
    def __init__(self,
                 master_window,
                 title: str,
                 data: Dict[str, Any],
                 window_map: Dict[str, Dict[str, Any]],
                 deactivate_button_command=None,
                 label_text: str = "Choose a category!"):
        """
        Initializes the generic root window.
        Args:
            master_window: The parent window (e.g., the main app window).
            title (str): The title of this window.
            data (Dict[str, Any]): The data dictionary containing category information.
            window_map (Dict[str, Dict[str, Any]]): A map to configure child windows.
                - Keys are category names.
                - Values are dictionaries containing:
                    - 'class': The child window class to instantiate.
                    - 'constructor_args': A list of parameter names (strings) or keywords
                                          to pass to the child window's constructor.
            deactivate_button_command (callable, optional): Command for a "Stop" button.
            label_text (str): The text for the main label.
        """
        super().__init__(master_window, title, width=400, height=500)
        self.data = data
        self.window_map = window_map
        self.deactivate_button_command = deactivate_button_command
        self.label.configure(text=label_text)
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # Child window instances will be stored here
        self.child_windows = {}

        # Configure rows under content_frame dynamically
        num_categories = len(self.data)
        # Each category button has its own row, plus an extra row for padding and optional deactivate button
        self.content_frame.grid_rowconfigure(tuple(range(1, num_categories + 1)), weight=1)

        row_offset = 1
        for category_name in self.data.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=category_name,
                command=lambda name=category_name: self.show_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1
        
        # Add a "Stop" button if a command is provided
        if self.deactivate_button_command:
            self.deactivate_button = customtkinter.CTkButton(
                self.content_frame,
                text="Stop",
                command=self.deactivate_button_command,
                fg_color="red"
            )
            # Place the stop button below the category buttons
            self.deactivate_button.grid(row=row_offset + 1, column=0, padx=20, pady=15, sticky="ew")

    def show_category_window(self, category_name: str):
        """
        Displays the selected category window using the configuration map.
        This method now dynamically builds the parameter list for the child window.
        """
        # ÚJ: Mentjük a jelenlegi Root Window pozícióját az App-ba, mielőtt elrejtjük
        if hasattr(self.master_window, 'update_shared_position'):
            self.master_window.update_shared_position(self)

        self.withdraw()  # Hides the current window

        # Get configuration for the selected category from the window map
        config = self.window_map.get(category_name)
        if not config:
            print(f"No configuration found for category: {category_name}")
            return

        window_class: WindowClass = config['class']
        
        # Get the existing window instance or create a new one
        window_instance = self.child_windows.get(category_name)
        
        if window_instance is None or not window_instance.winfo_exists():
            # Build the parameters list for the new window instance from the config
            params = []
            for arg_key in config['constructor_args']:
                if arg_key == 'self':
                    params.append(self)
                elif arg_key == 'category_name':
                    params.append(category_name)
                elif arg_key == 'category_data':
                    params.append(self.data[category_name])
                else:
                    # For all other parameters, get them from the current instance
                    params.append(getattr(self, arg_key))
            
            # Instantiate the window class with the gathered parameters
            window_instance = window_class(*params)
            
            # Store the new instance
            self.child_windows[category_name] = window_instance
        
        # ÚJ: Alkalmazzuk a mentett közös pozíciót az új ablakra megjelenítés előtt
        if hasattr(self.master_window, 'shared_position'):
            window_instance.geometry(self.master_window.shared_position)
        
        # Always bring the window to the front
        window_instance.deiconify()
        
        # Sync radio buttons if configured to do so
        if config.get('sync_radio', False):
            window_instance.sync_radio_buttons()