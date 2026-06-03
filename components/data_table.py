import customtkinter as ctk
from config.theme import *

class DataTable(ctk.CTkScrollableFrame):
    def __init__(self, parent, columns=[], col_widths=[], **kwargs):
        super().__init__(parent, fg_color=BG_CARD, **kwargs)
        self.columns = columns
        self.col_widths = col_widths if col_widths else [100] * len(columns)
        self.row_frames = []
        self.click_callback = None
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color="#1a1a2e", corner_radius=RADIUS_SM)
        header_frame.pack(fill="x", padx=2, pady=(2, 8))
        
        for i, col in enumerate(self.columns):
            label = ctk.CTkLabel(
                header_frame,
                text=col,
                font=("Segoe UI", 11, "bold"),
                text_color=ACCENT_TEAL,
                width=self.col_widths[i],
                anchor="w"
            )
            label.pack(side="left", padx=8, pady=8)
    
    def load_data(self, rows=[]):
        self.clear()
        for idx, row in enumerate(rows):
            bg = "#13131a" if idx % 2 == 0 else "#0f0f18"
            row_frame = ctk.CTkFrame(self, fg_color=bg, corner_radius=RADIUS_SM)
            row_frame.pack(fill="x", padx=2, pady=1)
            
            for i, cell in enumerate(row):
                label = ctk.CTkLabel(
                    row_frame,
                    text=str(cell),
                    font=("Segoe UI", 11),
                    text_color=TEXT_PRIMARY,
                    width=self.col_widths[i],
                    anchor="w"
                )
                label.pack(side="left", padx=8, pady=8)
            
            if self.click_callback:
                row_frame.bind("<Button-1>", lambda e, r=row: self.click_callback(r))
                row_frame.configure(cursor="hand2")
            
            self.row_frames.append(row_frame)
    
    def clear(self):
        for frame in self.row_frames:
            frame.destroy()
        self.row_frames = []
    
    def on_row_click(self, callback):
        self.click_callback = callback
