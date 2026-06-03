import customtkinter as ctk
from config.theme import *
import tkinter as tk

class BarChart(ctk.CTkFrame):
    def __init__(self, parent, data=[], labels=[], title="", **kwargs):
        super().__init__(parent, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS, **kwargs)
        
        if title:
            title_label = ctk.CTkLabel(self, text=title, font=("Segoe UI", 14, "bold"), text_color=TEXT_PRIMARY)
            title_label.pack(pady=(15, 5))
        
        self.canvas = tk.Canvas(self, bg=BG_CARD, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=(10, 20))
        
        self.data = data
        self.labels = labels
        self.bind("<Configure>", lambda e: self.draw())
    
    def update_data(self, data, labels):
        self.data = data
        self.labels = labels
        self.draw()
    
    def draw(self):
        self.canvas.delete("all")
        if not self.data:
            return
        
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        
        if width < 10 or height < 10:
            return
        
        max_val = max(self.data) if self.data else 1
        if max_val == 0:
            max_val = 1
        
        bar_count = len(self.data)
        if bar_count == 0:
            return
        
        margin = 40
        chart_width = width - 2 * margin
        chart_height = height - 2 * margin
        bar_width = chart_width / bar_count * 0.7
        gap = chart_width / bar_count * 0.3
        
        for i, (val, label) in enumerate(zip(self.data, self.labels)):
            x = margin + i * (bar_width + gap)
            bar_height = (val / max_val) * chart_height if max_val > 0 else 0
            y = height - margin - bar_height
            
            # Bar
            self.canvas.create_rectangle(x, y, x + bar_width, height - margin, fill=ACCENT_TEAL, outline="")
            
            # Value
            self.canvas.create_text(x + bar_width/2, y - 10, text=str(int(val)), fill=TEXT_PRIMARY, font=("Segoe UI", 9))
            
            # Label
            self.canvas.create_text(x + bar_width/2, height - margin + 15, text=label, fill=TEXT_SECONDARY, font=("Segoe UI", 9))
