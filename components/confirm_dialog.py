import customtkinter as ctk
from config.theme import *

class ConfirmDialog(ctk.CTkToplevel):
    def __init__(self, parent, message, on_confirm):
        super().__init__(parent)
        self.title("Konfirmasi")
        self.geometry("400x200")
        self.configure(fg_color=BG_APP)
        self.resizable(False, False)
        self.grab_set()
        
        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 200
        y = (self.winfo_screenheight() // 2) - 100
        self.geometry(f"400x200+{x}+{y}")
        
        container = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        msg_label = ctk.CTkLabel(container, text=message, font=("Segoe UI", 14), text_color=TEXT_PRIMARY, wraplength=320)
        msg_label.pack(pady=30, padx=20)
        
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
        btn_frame.pack(pady=(0, 20))
        
        yes_btn = ctk.CTkButton(btn_frame, text="Ya", width=100, height=36, command=lambda: [on_confirm(), self.destroy()])
        make_button_danger(yes_btn)
        yes_btn.pack(side="left", padx=5)
        
        no_btn = ctk.CTkButton(btn_frame, text="Batal", width=100, height=36, command=self.destroy)
        make_button_ghost(no_btn)
        no_btn.pack(side="left", padx=5)
