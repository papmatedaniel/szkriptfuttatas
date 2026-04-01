import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow
import math

class WeaponMorphingSelectionWindow(BaseNavWindow):
    """
    A konkrét Morph opciók kiválasztására szolgáló ablak rádiógombokkal.
    """
    def __init__(self, master_window, category_name, data, global_morph_vars):
        self.data = data
        self.current_category_name = category_name 
        self.global_morph_vars = global_morph_vars
        
        # Kikeresük az ehhez a kategóriához tartozó StringVar-t a szótárból
        self.radio_var = self.global_morph_vars.get(self.current_category_name)

        num_options = len(self.data)
        window_width = 400
        if num_options > 8:
            window_width = 600

        super().__init__(master_window, f"{category_name} Choose", width=window_width, height=500)
        self.label.configure(text=f"Choose the {category_name}!")

        # Rádiógombok generálása
        if num_options > 8:
            self.content_frame.grid_columnconfigure((0, 1), weight=1)
            self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=2)
            half_point = math.ceil(num_options / 2)
            options_list = list(self.data.keys())

            for i, option_key in enumerate(options_list):
                row = (i % half_point) + 1
                col = 0 if i < half_point else 1
                radiobutton = customtkinter.CTkRadioButton(
                    self.content_frame,
                    text=option_key,
                    command=self.radiobutton_event,
                    variable=self.radio_var,
                    value=self.data[option_key]
                )
                radiobutton.grid(row=row, column=col, pady=5, padx=15, sticky="w")
            last_row = half_point + 1
        else:
            self.content_frame.grid_columnconfigure(0, weight=1)
            self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)
            row_offset = 1
            for option_key in self.data.keys():
                radiobutton = customtkinter.CTkRadioButton(
                    self.content_frame,
                    text=option_key,
                    command=self.radiobutton_event,
                    variable=self.radio_var,
                    value=self.data[option_key]
                )
                radiobutton.grid(row=row_offset, column=0, pady=5, padx=20, sticky="w")
                row_offset += 1
            last_row = row_offset
        
        # Stop / Deactivate gomb
        # bonyolult lesz, mert a gombok engedelyezesenek allapotaval fugg ossze
        # self.deactivate_button = customtkinter.CTkButton(
        #     self.content_frame,
        #     text="Stop / Reset", 
        #     command=self.deactivate_morph_event
        # )
        # self.deactivate_button.grid(row=last_row, column=0, pady=20, padx=20, sticky="ew", columnspan=2 if num_options > 8 else 1)
        # last_row += 1 

        self.selected_label = customtkinter.CTkLabel(
            self.content_frame,
            text=f"Selected: {self.get_display_value(self.radio_var.get())}",
            font=customtkinter.CTkFont(size=14)
        )
        self.selected_label.grid(row=last_row, column=0, padx=20, pady=10, sticky="ew", columnspan=2 if num_options > 8 else 1)
        self.content_frame.grid_rowconfigure(last_row + 1, weight=1)

        self.sync_radio_buttons()

    def get_display_value(self, actual_value):
        for key, value in self.data.items():
            if value == actual_value:
                return key
        return "None selected"

    def radiobutton_event(self):
        selected_value = self.radio_var.get()
        display_value = self.get_display_value(selected_value)
        self.selected_label.configure(text=f"Selected: {display_value}")
        print(f"DEBUG: {self.current_category_name} global set to: '{selected_value}'")

    def deactivate_morph_event(self):
        if self.radio_var:
            self.radio_var.set("None selected")
            self.selected_label.configure(text=f"Selected: {self.get_display_value('None selected')}")
            print(f"DEBUG: {self.current_category_name} reset to None selected.")
        self.sync_radio_buttons()

    def sync_radio_buttons(self):
        if self.radio_var:
            global_value = self.radio_var.get()
            if global_value in self.data.values():
                self.radio_var.set(global_value)
            else:
                self.radio_var.set("None selected")
            self.selected_label.configure(text=f"Selected: {self.get_display_value(self.radio_var.get())}")