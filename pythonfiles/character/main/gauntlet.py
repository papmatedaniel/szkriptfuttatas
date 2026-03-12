import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow


class GauntletsSubSelectionWindow(BaseNavWindow):
    """
    The Gauntlets sub-category window, which contains checkboxes.
    """
    def __init__(self, master_window, sub_category_name, data, global_left_gauntlet_status, global_right_gauntlet_status):
        super().__init__(master_window, f"Main - {sub_category_name} Choose", width=400, height=300)
        self.data = data
        self.global_left_gauntlet_status = global_left_gauntlet_status
        self.global_right_gauntlet_status = global_right_gauntlet_status

        self.label.configure(text=f"Choose the {sub_category_name} type!")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=2)

        self.left_gauntlet_var = self.global_left_gauntlet_status
        self.right_gauntlet_var = self.global_right_gauntlet_status

        # Left gauntlet checkbox
        self.left_gauntlet_checkbox = customtkinter.CTkCheckBox(
            self.content_frame,
            text="Hide left gauntlet",
            command=self.left_gauntlet_event,
            variable=self.left_gauntlet_var
        )
        self.left_gauntlet_checkbox.grid(row=1, column=0, pady=10, padx=20, sticky="w")

        # Right Gauntlet checkbox
        self.right_gauntlet_checkbox = customtkinter.CTkCheckBox(
            self.content_frame,
            text="Hide right gauntlet",
            command=self.right_gauntlet_event,
            variable=self.right_gauntlet_var
        )
        self.right_gauntlet_checkbox.grid(row=2, column=0, pady=10, padx=20, sticky="w")

        # Deactivate all button
        self.deactivate_all_button = customtkinter.CTkButton(
            self.content_frame,
            text="Reset gauntlets",
            command=self.deactivate_all_gauntlets
        )
        self.deactivate_all_button.grid(row=3, column=0, pady=20, padx=20, sticky="ew", columnspan=2)

        self.status_label = customtkinter.CTkLabel(self.content_frame, text="Status: Gauntlets hidden", font=customtkinter.CTkFont(size=14))
        self.status_label.grid(row=4, column=0, padx=20, pady=10, sticky="ew", columnspan=2)
        self._update_status_label() # Update initial status

    def left_gauntlet_event(self):
        """Event handler for left gauntlet checkbox."""
        if self.left_gauntlet_var.get():
            command = self.data.get("Left gauntlet", "No command")
            print(f"Left gauntlet hidden. Parancs: {command}")
        else:
            print("Left gauntlet reset.")
        self._update_status_label()

    def right_gauntlet_event(self):
        """Event handler for right gauntlet checkbox."""
        if self.right_gauntlet_var.get():
            command = self.data.get("Right gauntlet", "No command")
            print(f"Right gauntlet hidden. Parancs: {command}")
        else:
            print("Right gauntlet reset.")
        self._update_status_label()

    def deactivate_all_gauntlets(self):
        """Deactivates all gauntlets."""
        self.left_gauntlet_var.set(False)
        self.right_gauntlet_var.set(False)
        print("All gauntlets reset.")
        self._update_status_label()

    def _update_status_label(self):
        """Updates the status label according to the current state of the gauntlets."""
        left_active = self.left_gauntlet_var.get()
        right_active = self.right_gauntlet_var.get()

        status_texts = []
        if left_active:
            status_texts.append("Left Gauntlet Hidden")
        if right_active:
            status_texts.append("Right Gauntlet Hidden")

        if not status_texts:
            self.status_label.configure(text="Status: Gauntlets untouched")
        else:
            self.status_label.configure(text="Status: " + ", ".join(status_texts))

