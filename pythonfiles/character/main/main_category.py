import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
from pythonfiles.character.main.gauntlet import GauntletsSubSelectionWindow
from pythonfiles.character.main.godmode import GodModeSubSelectionWindow


class MainCategoryWindow(BaseNavWindow):
    """
    The "Main" category window, which contains sub-category buttons.
    """

    def __init__(self, master_window, main_data_subdict, global_godmode_status, global_left_gauntlet_status, global_right_gauntlet_status):
        super().__init__(master_window, "Main categories", width=400, height=450)
        self.main_data_subdict = main_data_subdict
        self.global_godmode_status = global_godmode_status
        self.global_left_gauntlet_status = global_left_gauntlet_status
        self.global_right_gauntlet_status = global_right_gauntlet_status

        self.label.configure(text="Choose subcategory!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        num_buttons = len(self.main_data_subdict)
        self.content_frame.grid_rowconfigure(tuple(range(1, num_buttons + 1)), weight=1)
        self.content_frame.grid_rowconfigure(num_buttons + 1, weight=1) # Extra row for padding

        row_offset = 1
        for sub_category_name in self.main_data_subdict.keys():
            button = customtkinter.CTkButton(
                self.content_frame,
                text=sub_category_name,
                command=lambda name=sub_category_name: self.show_main_sub_category_window(name)
            )
            button.grid(row=row_offset, column=0, padx=20, pady=10, sticky="ew")
            row_offset += 1


        # References to sub-category windows
        self.god_window = None
        self.gauntlets_window = None

    def show_main_sub_category_window(self, sub_category_name):
        """
        Displays the main sub-category window.
        """
        self.withdraw() # Hides the current window

        if sub_category_name == "Godmode":
            if self.god_window is None or not self.god_window.winfo_exists():
                # Creates the Godmode sub-window with radio buttons
                self.god_window = GodModeSubSelectionWindow(self, sub_category_name, self.main_data_subdict[sub_category_name], self.global_godmode_status)
            self.god_window.deiconify()
            self.child_windows["Godmode"] = self.god_window

        elif sub_category_name == "Gauntlets":
            if self.gauntlets_window is None or not self.gauntlets_window.winfo_exists():
                # Creates the Gauntlets sub-window with checkboxes
                self.gauntlets_window = GauntletsSubSelectionWindow(self, sub_category_name, self.main_data_subdict[sub_category_name],
                                                                 self.global_left_gauntlet_status, self.global_right_gauntlet_status)
            self.gauntlets_window.deiconify()
            self.child_windows["Gauntlets"] = self.gauntlets_window

