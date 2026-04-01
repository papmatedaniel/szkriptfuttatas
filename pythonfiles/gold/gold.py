import customtkinter
from pythonfiles.app_.basenav_window import BaseNavWindow


class GoldWindow(BaseNavWindow):
    """
    Window for setting the gold amount.
    """
    def __init__(self, master_window, title_text, global_gold_amount):
        super().__init__(master_window, title_text, width=350, height=250)
        self.global_gold_amount = global_gold_amount # Global gold variable
        self.label.configure(text="Give amount of gold:")
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=1)

        # Entry field for gold amount
        self.gold_amount_entry = customtkinter.CTkEntry(
            self.content_frame,
            placeholder_text="Pl. 1000000",
            width=200
        )
        self.gold_amount_entry.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        # Add button
        self.add_gold_button = customtkinter.CTkButton(
            self.content_frame,
            text="Add gold",
            command=self.add_gold
        )
        self.add_gold_button.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        # Stop button
        # self.stop_button = customtkinter.CTkButton(
        #     self.content_frame,
        #     text="Stop",
        #     command=self.stop_gold
        # )
        # self.stop_button.grid(row=3, column=0, padx=20, pady=10, sticky="ew")

        # Status label
        self.status_label = customtkinter.CTkLabel(
            self.content_frame,
            text="",
            font=customtkinter.CTkFont(size=12),
            text_color="grey"
        )
        self.status_label.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

        self.content_frame.grid_rowconfigure((0, 1, 2, 3, 4), weight=0) # Fixed size rows for widgets
        self.content_frame.grid_rowconfigure(5, weight=1) # Last row for padding


    def add_gold(self):
        """
        Adds the specified amount of gold and prints the command to the console.
        Also updates the global gold amount.
        """
        try:
            amount_str = self.gold_amount_entry.get()
            amount = int(amount_str)
            if amount < 0:
                self.status_label.configure(text_color="red", text="Error: Gold amount cannot be negative.")
                return

            command = f"Money.Add(GetLocalHero(), {amount}, 2)"
            print(f"Mondey add: {command}")
            self.status_label.configure(text_color="green", text=f"Successfully added: {amount} gold! Parancs: {command}")
            self.global_gold_amount.set(str(amount)) # Updates the global variable
            self.gold_amount_entry.delete(0, customtkinter.END) # Clear entry field content
        except ValueError:
            self.status_label.configure(text_color="red", text="Error: Only type numbers!")
        except Exception as e:
            self.status_label.configure(text_color="red", text=f"Something went wrong: {e}")
            print(f"An error occured while adding gold: {e}")

    def stop_gold(self):
        """
        Sets the gold amount to 0.
        """
        command = f"Money.Set(GetLocalHero(), 0)"
        print(f"Mondey set: {command}")
        self.status_label.configure(text_color="green", text=f"Successfully set gold to 0! Parancs: {command}")
        self.global_gold_amount.set("0")
        self.gold_amount_entry.delete(0, customtkinter.END)