import customtkinter as ctk
from config.theme import *

class FormPopup(ctk.CTkToplevel):
    def __init__(self, parent, title, width=500, height=600):
        super().__init__(parent)
        self.title(title)
        self.geometry(f"{width}x{height}")
        self.configure(fg_color=BG_APP)
        self.resizable(False, False)
        self.grab_set()
        
        # Center window
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
        
        # Container
        container = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=RADIUS_LG, border_width=1, border_color=BORDER_GLASS)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(container, text=title, font=("Segoe UI", 18, "bold"), text_color=TEXT_PRIMARY)
        title_label.pack(pady=(20, 10))
        
        # Scrollable content
        self.content = ctk.CTkScrollableFrame(container, fg_color="transparent")
        self.content.pack(fill="both", expand=True, padx=20, pady=(10, 10))
        
        # Error label
        self.error_label = ctk.CTkLabel(container, text="", text_color=ACCENT_RED, font=("Segoe UI", 10))
        self.error_label.pack(pady=(0, 5))
        
        # Buttons
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=(5, 20))
        
        self.submit_btn = ctk.CTkButton(btn_frame, text="Simpan", command=self.on_submit, height=36)
        make_button_primary(self.submit_btn)
        self.submit_btn.pack(side="right", padx=(5, 0))
        
        cancel_btn = ctk.CTkButton(btn_frame, text="Batal", command=self.destroy, height=36)
        make_button_ghost(cancel_btn)
        cancel_btn.pack(side="right")
        
        self.fields = {}
    
    def add_field(self, label, widget_type="entry", **kwargs):
        frame = ctk.CTkFrame(self.content, fg_color="transparent")
        frame.pack(fill="x", pady=8)
        
        lbl = ctk.CTkLabel(frame, text=label, text_color=TEXT_PRIMARY, font=("Segoe UI", 12), anchor="w")
        lbl.pack(anchor="w", pady=(0, 5))
        
        if widget_type == "entry":
            widget = ctk.CTkEntry(frame, fg_color="#1e1e2e", border_color=BORDER_GLASS, text_color=TEXT_PRIMARY, height=36, **kwargs)
        elif widget_type == "textbox":
            widget = ctk.CTkTextbox(frame, fg_color="#1e1e2e", border_color=BORDER_GLASS, text_color=TEXT_PRIMARY, height=80, **kwargs)
        elif widget_type == "combobox":
            widget = ctk.CTkComboBox(frame, fg_color="#1e1e2e", border_color=BORDER_GLASS, text_color=TEXT_PRIMARY, button_color=ACCENT_TEAL, button_hover_color=ACCENT_CYAN, height=36, **kwargs)
        elif widget_type == "checkbox":
            widget = ctk.CTkCheckBox(frame, text="", fg_color=ACCENT_TEAL, hover_color=ACCENT_CYAN, **kwargs)
        else:
            widget = ctk.CTkEntry(frame, **kwargs)
        
        widget.pack(fill="x")
        self.fields[label] = widget
        return widget
    
    def get_values(self):
        values = {}
        for label, widget in self.fields.items():
            if isinstance(widget, ctk.CTkEntry):
                values[label] = widget.get()
            elif isinstance(widget, ctk.CTkTextbox):
                values[label] = widget.get("1.0", "end-1c")
            elif isinstance(widget, ctk.CTkComboBox):
                values[label] = widget.get()
            elif isinstance(widget, ctk.CTkCheckBox):
                values[label] = widget.get() == 1
        return values
    
    def show_error(self, msg):
        self.error_label.configure(text=msg)
    
    def on_submit(self):
        pass
