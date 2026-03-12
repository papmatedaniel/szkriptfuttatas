import customtkinter

class BaseNavWindow(customtkinter.CTkToplevel):
    """
    Base class for navigation windows, handles back logic and basic layout.
    Positions all windows based on the shared global position.
    """
    def __init__(self, master_window, title_text="Window", width=400, height=500):
        super().__init__(master_window)
        self.master_window = master_window
        self.title(title_text)

        # ÚJ: Megpróbáljuk alkalmazni a szülő ablak által tárolt közös pozíciót
        if hasattr(self.master_window, 'shared_position'):
            # Alkalmazzuk a mentett koordinátákat (+X+Y formátumban)
            self.geometry(f"{width}x{height}{self.master_window.shared_position}")
        else:
            # Ha nincs mentett pozíció (pl. első futás), középre helyezzük
            self.geometry(f"{width}x{height}")
            self.update_idletasks() # Szükséges a pontos méretek lekéréséhez
            screen_width = self.winfo_screenwidth()
            screen_height = self.winfo_screenheight()
            x = (screen_width / 2) - (width / 2)
            y = (screen_height / 2) - (height / 2)
            self.geometry(f"+{int(x)}+{int(y)}")

        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1) # Allows content to expand

        # Frame for content to make grid management easier within the window
        self.content_frame = customtkinter.CTkScrollableFrame(self, corner_radius=0)
        self.content_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.content_frame.grid_columnconfigure(0, weight=1)

        self.label = customtkinter.CTkLabel(self.content_frame, text=title_text, font=customtkinter.CTkFont(size=20, weight="bold"))
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # Back button at the bottom of every navigation window
        self.back_button = customtkinter.CTkButton(self, text="Back to previous window", command=self.go_back)
        self.back_button.grid(row=1, column=0, padx=20, pady=10, sticky="s")

        # This list will store references to child windows
        self.child_windows = {}

    def go_back(self):
        """
        Goes back to the previous (parent) window and updates the shared position.
        """
        # ÚJ: Mentjük az ablak pozícióját a szülő App osztályba, mielőtt eltűnik
        if hasattr(self.master_window, 'update_shared_position'):
            self.master_window.update_shared_position(self)

        self.withdraw() # Elrejtjük az aktuális ablakot

        # ÚJ: Frissítjük a főablak pozícióját is a mentett értékre, mielőtt megjelenne
        if hasattr(self.master_window, 'shared_position'):
            self.master_window.geometry(self.master_window.shared_position)

        self.master_window.deiconify() # Megjelenítjük a főablakot

    def on_closing(self):
        """
        Handles the window close event. Hides the window and updates position.
        """
        # Mentés bezárás (X gomb) esetén is
        if hasattr(self.master_window, 'update_shared_position'):
            self.master_window.update_shared_position(self)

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
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)