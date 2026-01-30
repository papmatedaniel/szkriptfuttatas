import customtkinter


class BaseNavWindow(customtkinter.CTkToplevel):
    """
    Base class for navigation windows, handles back logic and basic layout.
    Positions all windows in the center of the screen.
    """
    def __init__(self, master_window, title_text="Window", width=400, height=500):
        super().__init__(master_window)
        self.master_window = master_window
        self.title(title_text)
        self.geometry(f"{width}x{height}") # Sets window size

        # Set window position to the center of the screen
        self.update_idletasks() # Necessary for accurate winfo_width/height
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width / 2) - (width / 2)
        y = (screen_height / 2) - (height / 2)
        self.geometry(f"+{int(x)}+{int(y)}")

        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1) # Allows content to expand

        # Frame for content to make grid management easier within the window
        # Use CTkScrollableFrame for long lists
        self.content_frame = customtkinter.CTkScrollableFrame(self, corner_radius=0)
        self.content_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        # Default column configuration, subclasses can override if more columns are needed
        self.content_frame.grid_columnconfigure(0, weight=1)

        self.label = customtkinter.CTkLabel(self.content_frame, text=title_text, font=customtkinter.CTkFont(size=20, weight="bold"))
        # Label is placed in row 0, spanning 1 column by default.
        # CharacterSelectionWindow overrides if 2-column layout is needed.
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # Back button at the bottom of every navigation window
        self.back_button = customtkinter.CTkButton(self, text="Back to previous window", command=self.go_back)
        self.back_button.grid(row=1, column=0, padx=20, pady=10, sticky="s") # "s" for bottom alignment

        # This list will store references to child windows
        self.child_windows = {}

    def go_back(self):
        """
        Goes back to the previous (parent) window.
        """
        self.withdraw() # Hides the current window
        self.master_window.deiconify() # Displays the previous window

    def on_closing(self):
        """
        Handles the window close event. Hides the window instead of destroying it.
        """
        # Hide all child windows before hiding the current one
        for child_window in self.child_windows.values():
            if child_window and child_window.winfo_exists():
                child_window.withdraw()
        self.withdraw()



class SimpleInfoPage(BaseNavWindow):
    """
    Simple info page that does not belong to characters.
    """
    def __init__(self, master_window, title_text):
        super().__init__(master_window, title_text, width=400, height=300)
        self.label.configure(text=f"{title_text}\nThis is a basic information display page.")
        # Label is placed in row 0, spanning 1 column by default.
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

