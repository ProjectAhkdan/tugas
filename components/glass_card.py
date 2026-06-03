import customtkinter as ctk
from config.theme import *

class GlassCard(ctk.CTkFrame):
    def __init__(self, parent, title=None, padding=16, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(
            fg_color=BG_CARD,
            border_color=BORDER_GLASS,
            corner_radius=RADIUS_LG,
            border_width=1
        )
        
        self.inner = ctk.CTkFrame(self, fg_color="transparent")
        self.inner.pack(fill="both", expand=True, padx=padding, pady=padding)
        
        if title:
            title_label = ctk.CTkLabel(
                self.inner,
                text=title,
                font=("Segoe UI", 16, "bold"),
                text_color=TEXT_PRIMARY
            )
            title_label.pack(anchor="w", pady=(0, 12))
