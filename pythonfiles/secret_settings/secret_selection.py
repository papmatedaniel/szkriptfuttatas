import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
import math

class SecretSelectionWindow(BaseNavWindow):
    def __init__(self, master_window, category_name, data, global_secret_command):
        self.data = data
        self.global_secret_command = global_secret_command
        
        # Biztonsági ellenőrzés: csak a string értékeket tartjuk meg rádiógombnak
        self.clean_data = {k: v for k, v in self.data.items() if isinstance(v, str)}
        
        num_options = len(self.clean_data)
        window_width = 400 if num_options <= 8 else 600

        super().__init__(master_window, f"Selection: {category_name}", width=window_width, height=500)

        self.label.configure(text=f"Select {category_name} Option")
        self.radio_var = customtkinter.StringVar(value="None selected")
        self.radio_buttons = {}

        # Gombok generálása (ugyanaz a logika, mint a teleportnál)
        self.setup_ui(num_options)
        self.sync_radio_buttons()

    def setup_ui(self, num_options):
        # Itt a teleport_selection-ben látott rácsos (grid) elrendezést használjuk
        options_list = list(self.data.keys())
        is_multi_col = num_options > 8
        half_point = math.ceil(num_options / 2) if is_multi_col else num_options

        for i, option_name in enumerate(options_list):
            col = 0 if not is_multi_col or i < half_point else 1
            row = (i % half_point) + 1
            
            rb = customtkinter.CTkRadioButton(
                self.content_frame,
                text=option_name,
                variable=self.radio_var,
                value=self.data[option_name], # A parancs kerül az értékbe
                command=self.handle_selection
            )
            rb.grid(row=row, column=col, pady=5, padx=20, sticky="w")
            self.radio_buttons[self.data[option_name]] = rb

        # Stop Gomb
        # stop_row = half_point + 1
        # self.stop_btn = customtkinter.CTkButton(
        #     self.content_frame, 
        #     text="STOP", 
        #     fg_color="red", 
        #     hover_color="darkred",
        #     command=self.stop_action
        # )
        # self.stop_btn.grid(row=stop_row, column=0, columnspan=2 if is_multi_col else 1, pady=20)

    def handle_selection(self):
        val = self.radio_var.get()
        self.global_secret_command.set(val)
        print(f"[SECRET] Active: {val}")

    def stop_action(self):
        self.global_secret_command.set("None selected")
        self.radio_var.set("None selected")
        print("[SECRET] All stopped.")

    def sync_radio_buttons(self):
        if self.global_secret_command:
            current_val = self.global_secret_command.get()
            if current_val in self.radio_buttons:
                self.radio_var.set(current_val)
            else:
                self.radio_var.set("None selected")