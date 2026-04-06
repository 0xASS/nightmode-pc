import customtkinter as ctk
import tkinter as tk
import platform

# Windows-specific system calls for click-through
if platform.system() == "Windows":
    import ctypes

# Design Constants
BG_COLOR = "#0B1117"      # Main background
CARD_COLOR = "#1A232E"    # Card background
ACCENT_COLOR = "#00C2E0"  # Cyan/Blue accent
TEXT_MAIN = "#FFFFFF"     # White text
TEXT_SUB = "#8A9BA8"      # Grayish sub-text

ctk.set_appearance_mode("dark")

class NightModeApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("Night Mode")
        self.geometry("620x380")
        self.configure(fg_color=BG_COLOR)
        self.attributes("-topmost", True)
        self.resizable(False, False)

        # State variables
        self.is_on = False
        self.overlay = None
        self.current_alpha = 0.30
        self.current_color = "#040676" 

        self.setup_ui()

    def setup_ui(self):
        # 1. Header with Moon Icon
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        # FIXED: Removed align="w"
        header_frame.pack(pady=(20, 10), padx=30, anchor="nw")
        
        icon_label = ctk.CTkLabel(header_frame, text="🌙", font=("Segoe UI", 24), text_color=ACCENT_COLOR)
        icon_label.pack(side="left", padx=(0, 10))
        
        title_label = ctk.CTkLabel(header_frame, text="Night Mode", font=("Segoe UI", 22, "bold"), text_color=TEXT_MAIN)
        title_label.pack(side="left")

        # 2. Main Content Container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        # --- LEFT CARD: Intensity ---
        self.left_card = ctk.CTkFrame(container, fg_color=CARD_COLOR, corner_radius=20)
        self.left_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.toggle_btn = ctk.CTkButton(
            self.left_card, 
            text="Enable Night Filter", 
            command=self.toggle_filter,
            font=("Segoe UI", 16, "bold"),
            fg_color="#1E60D2",
            hover_color="#1547A1",
            height=45,
            corner_radius=22
        )
        self.toggle_btn.pack(pady=(30, 20), padx=25, fill="x")

        ctk.CTkLabel(self.left_card, text="Intensity", font=("Segoe UI", 14), text_color=TEXT_SUB).pack(anchor="w", padx=30)
        
        self.val_label = ctk.CTkLabel(self.left_card, text=f"{self.current_alpha:.2f}", font=("Segoe UI", 36, "bold"), text_color=TEXT_MAIN)
        self.val_label.pack(anchor="w", padx=30)

        self.slider = ctk.CTkSlider(
            self.left_card, 
            from_=0.05, to=1.0, 
            button_color="#FFFFFF",
            progress_color=ACCENT_COLOR,
            button_hover_color="#E0E0E0",
            command=self.update_alpha
        )
        self.slider.set(self.current_alpha)
        self.slider.pack(pady=(10, 30), padx=25, fill="x")

        # --- RIGHT CARD: Tint Color ---
        self.right_card = ctk.CTkFrame(container, fg_color=CARD_COLOR, corner_radius=20, width=200)
        self.right_card.pack(side="left", fill="both", expand=False, padx=(10, 0))
        self.right_card.pack_propagate(False)

        ctk.CTkLabel(self.right_card, text="Tint Color", font=("Segoe UI", 16, "bold"), text_color=TEXT_MAIN).pack(pady=(25, 15), padx=20, anchor="w")

        swatch_container = ctk.CTkFrame(self.right_card, fg_color="transparent")
        swatch_container.pack(fill="x", padx=15)

        self.add_color_btn(swatch_container, "#001849") # Deep Blue 
        self.add_color_btn(swatch_container, "#42566E") # Steel Gray
        self.add_color_btn(swatch_container, "#000000") # Pure Black   

    def add_color_btn(self, parent, color):
        btn = ctk.CTkButton(
            parent, text="", fg_color=color, width=45, height=45, 
            corner_radius=10, border_width=0, hover_color=color,
            command=lambda c=color: self.set_color(c)
        )
        btn.pack(side="left", padx=5)

    def create_overlay(self):
        if self.overlay: return
        self.overlay = tk.Toplevel(self)
        self.overlay.overrideredirect(True)
        self.overlay.attributes("-topmost", True)
        self.overlay.attributes("-alpha", self.current_alpha)
        self.overlay.configure(bg=self.current_color)
        
        w, h = self.overlay.winfo_screenwidth(), self.overlay.winfo_screenheight()
        self.overlay.geometry(f"{w}x{h}+0+0")

        if platform.system() == "Windows":
            self.make_click_through(self.overlay)
        self.lift()

    def make_click_through(self, window):
        window.update() 
        hwnd = int(window.wm_frame(), 16)
        style = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
        ctypes.windll.user32.SetWindowLongW(hwnd, -20, style | 0x00080000 | 0x00000020)

    def toggle_filter(self):
        self.is_on = not self.is_on
        if self.is_on:
            self.create_overlay()
            self.toggle_btn.configure(text="Disable Night Filter", fg_color="#F44336")
        else:
            if self.overlay: self.overlay.destroy()
            self.overlay = None
            self.toggle_btn.configure(text="Enable Night Filter", fg_color="#1E60D2")

    def update_alpha(self, val):
        self.current_alpha = val
        self.val_label.configure(text=f"{val:.2f}")
        if self.overlay:
            self.overlay.attributes("-alpha", self.current_alpha)

    def set_color(self, color):
        self.current_color = color
        if self.overlay:
            self.overlay.configure(bg=color)

if __name__ == "__main__":
    app = NightModeApp()
    app.mainloop()