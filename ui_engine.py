import tkinter as tk
import threading
import time

class MJVisuals:
    def __init__(self):
        self.root = None
        self.canvas = None
        self.circle = None
        self.glow_circle = None
        self.status_text = None
        self.is_running = False
        self.listening = False
        self.hologram_mode = False
        self.commanding = False
        self.thread = threading.Thread(target=self._run_ui, daemon=True)

    def start(self):
        """Starts the MJ UI in a separate thread."""
        self.is_running = True
        self.thread.start()

    def toggle_hologram(self):
        """Toggles Hologram Mode."""
        self.hologram_mode = not self.hologram_mode

    def set_commanding(self, state):
        """Toggles the 'Crazy' commanding interface."""
        self.commanding = state

    def _run_ui(self):
        self.root = tk.Tk()
        self.root.title("MJ Core")
        self.root.geometry("300x350")
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")

        self.canvas = tk.Canvas(self.root, width=300, height=300, bg="black", highlightthickness=0)
        self.canvas.pack()

        # Create the AI core circle
        self.glow_circle = self.canvas.create_oval(70, 70, 230, 230, outline="#00e5ff", width=2)
        self.circle = self.canvas.create_oval(100, 100, 200, 200, outline="#00e5ff", width=4, fill="#002b36")
        
        self.status_text = tk.Label(self.root, text="MJ: IDLE", fg="#00e5ff", bg="black", font=("Helvetica", 14, "bold"))
        self.status_text.pack(pady=5)

        self._animate()
        self.root.mainloop()

    def _animate(self):
        """Animates the core circle."""
        import random
        size = 0
        glow_size = 0
        growing = True
        
        while self.is_running:
            if self.commanding:
                # CRAZY MODE: Rapid color shifts and wild pulsing
                crazy_colors = ["#ff0000", "#00ff00", "#0000ff", "#ffff00", "#ff00ff", "#00ffff", "#ffffff"]
                color = random.choice(crazy_colors)
                s = random.randint(0, 50)
                self.root.after(0, lambda c=color, sz=s: self.canvas.itemconfig(self.circle, outline=c, fill="#1a1a1a", width=random.randint(2, 10)))
                self.root.after(0, lambda sz=s: self.canvas.coords(self.circle, 100-sz, 100-sz, 200+sz, 200+sz))
                self.root.after(0, lambda: self.status_text.config(text="MJ: EXECUTING COMMAND!!!", fg=color))
                time.sleep(0.03) # Faster for crazy effect
                continue

            if self.hologram_mode:
                # Futuristic hologram effect
                color = "#ff00ff" # Magenta/Neon for hologram
                glow_color = "#00ffff"
                self.root.after(0, lambda: self.canvas.itemconfig(self.circle, outline=color, fill="#1a001a"))
                self.root.after(0, lambda: self.canvas.itemconfig(self.glow_circle, outline=glow_color))
                self.root.after(0, lambda: self.status_text.config(text="MJ: HOLOGRAM ACTIVE", fg=color))
                
                # Faster pulsing for hologram
                glow_size = (glow_size + 5) % 40
                self.root.after(0, lambda gs=glow_size: self.canvas.coords(self.glow_circle, 70-gs, 70-gs, 230+gs, 230+gs))
            else:
                # Normal mode
                self.root.after(0, lambda: self.canvas.itemconfig(self.circle, outline="#00e5ff", fill="#002b36"))
                self.root.after(0, lambda: self.canvas.itemconfig(self.glow_circle, outline="#00e5ff"))
                
                if self.listening:
                    if growing:
                        size += 2
                        if size >= 20: growing = False
                    else:
                        size -= 2
                        if size <= 0: growing = True
                    
                    self.root.after(0, lambda s=size: self.canvas.coords(self.circle, 100-s, 100-s, 200+s, 200+s))
                    self.root.after(0, lambda: self.status_text.config(text="MJ: LISTENING...", fg="#00e5ff"))
                else:
                    self.root.after(0, lambda: self.canvas.coords(self.circle, 100, 100, 200, 200))
                    self.root.after(0, lambda: self.status_text.config(text="MJ: IDLE", fg="#555555"))
            
            time.sleep(0.05)

    def set_listening(self, state):
        """Changes the UI state to listening or idle."""
        self.listening = state

# Global instance
mj_ui = MJVisuals()
