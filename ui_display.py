import cv2
import tkinter as tk
from tkinter import ttk

class RouletteUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Roulette UI")
        self.camera_feed = None
        self.create_widgets()
        self.update_camera_feed()

    def create_widgets(self):
        # Frame for camera feed
        self.feed_frame = ttk.Frame(self.root)
        self.feed_frame.grid(row=0, column=0, padx=10, pady=10)

        self.video_label = tk.Label(self.feed_frame)
        self.video_label.pack()

        # Number display
        self.number_display = tk.Label(self.root, text="Number: 0", font=("Helvetica", 48))
        self.number_display.grid(row=1, column=0)

        # Statistics
        self.statistics_label = tk.Label(self.root, text="Statistics: ", font=("Helvetica", 14))
        self.statistics_label.grid(row=2, column=0)

        # Spin history
        self.spin_history_label = tk.Label(self.root, text="Spin History: ", font=("Helvetica", 14))
        self.spin_history_label.grid(row=3, column=0)

        # Hot/Cold numbers
        self.hot_cold_label = tk.Label(self.root, text="Hot/Cold Numbers: ", font=("Helvetica", 14))
        self.hot_cold_label.grid(row=4, column=0)

        # Color distribution
        self.color_distribution_label = tk.Label(self.root, text="Color Distribution: ", font=("Helvetica", 14))
        self.color_distribution_label.grid(row=5, column=0)

    def update_camera_feed(self):
        # Open the camera feed
        self.camera_feed = cv2.VideoCapture(0)
        self.show_camera_feed()

    def show_camera_feed(self):
        ret, frame = self.camera_feed.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)
        self.video_label.after(20, self.show_camera_feed)

    def on_closing(self):
        if self.camera_feed:
            self.camera_feed.release()
        self.root.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    app = RouletteUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()