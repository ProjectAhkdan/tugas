import customtkinter as ctk
from config.theme import *

class StatCard(ctk.CTkFrame):
    def __init__(self, parent, label, value, accent_color=ACCENT_TEAL, icon=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(
            fg_color=BG_CARD,
            border_color=BORDER_GLASS,
            corner_radius=RADIUS_LG,
            border_width=1
        )
        
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=20, pady=16)
        
        if icon:
            icon_label = ctk.CTkLabel(content, text=icon, font=("Segoe UI", 24), text_color=accent_color)
            icon_label.pack(anchor="w")
        
        self.value_label = ctk.CTkLabel(
            content,
            text=str(value),
            font=("Segoe UI", 32, "bold"),
            text_color=TEXT_PRIMARY
        )
        self.value_label.pack(anchor="w", pady=(4, 2))
        
        label_widget = ctk.CTkLabel(
            content,
            text=label,
            font=("Segoe UI", 12),
            text_color=TEXT_SECONDARY
        )
        label_widget.pack(anchor="w")
    
    def update_value(self, new_value):
        self.value_label.configure(text=str(new_value))
