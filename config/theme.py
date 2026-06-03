# Liquid Glass Theme Configuration

# Background Colors
BG_APP = "#0a0a0f"
BG_SIDEBAR = "#111118"
BG_CARD = "#13131a"
BG_CARD_HOVER = "#1a1a24"
BORDER_GLASS = "#2a2a3a"

# Accent Colors
ACCENT_TEAL = "#00d4aa"
ACCENT_CYAN = "#00b8d9"
ACCENT_AMBER = "#f59e0b"
ACCENT_RED = "#ef4444"

# Text Colors
TEXT_PRIMARY = "#f0f0f5"
TEXT_SECONDARY = "#8888aa"
TEXT_MUTED = "#55556a"

# Radius
RADIUS_SM = 8
RADIUS_MD = 12
RADIUS_LG = 16

# Sidebar
SIDEBAR_WIDTH = 220
HEADER_HEIGHT = 56

def apply_glass_style(widget):
    """Apply glass style to a widget"""
    widget.configure(
        fg_color=BG_CARD,
        border_color=BORDER_GLASS,
        corner_radius=RADIUS_LG,
        border_width=1
    )
    return widget

def make_button_primary(btn):
    """Style button with primary accent"""
    btn.configure(
        fg_color=ACCENT_TEAL,
        text_color="#000000",
        hover_color=ACCENT_CYAN,
        corner_radius=RADIUS_MD,
        border_width=0
    )
    return btn

def make_button_danger(btn):
    """Style button with danger accent"""
    btn.configure(
        fg_color="#3a1a1a",
        text_color=ACCENT_RED,
        hover_color="#4a2020",
        corner_radius=RADIUS_MD,
        border_color=ACCENT_RED,
        border_width=1
    )
    return btn

def make_button_ghost(btn):
    """Style button with ghost/outline style"""
    btn.configure(
        fg_color="transparent",
        text_color=TEXT_SECONDARY,
        hover_color=BG_CARD_HOVER,
        corner_radius=RADIUS_MD,
        border_color=BORDER_GLASS,
        border_width=1
    )
    return btn
