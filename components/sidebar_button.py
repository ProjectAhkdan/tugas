import customtkinter as ctk
from config.theme import *

class SidebarButton(ctk.CTkButton):
    def __init__(self, parent, text, icon_char, command, **kwargs):
        super().__init__(
            parent,
            text=f"  {icon_char}  {text}",
            command=command,
            fg_color="transparent",
            text_color=TEXT_SECONDARY,
            hover_color=BG_CARD_HOVER,
            corner_radius=RADIUS_MD,
            anchor="w",
            font=("Segoe UI", 13),
            height=40,
            **kwargs
        )
        self.is_active = False
    
    def set_active(self, active):
        self.is_active = active
        if active:
            self.configure(fg_color="#1a2a2a", text_color=ACCENT_TEAL)
        else:
            self.configure(fg_color="transparent", text_color=TEXT_SECONDARY)
