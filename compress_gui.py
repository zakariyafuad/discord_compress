import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

# ==================================================
# DISCORD SHRINKER™ FILE PICKER EDITION
# "why were folders even a thing?"
# ==================================================

TARGET_SIZE_MB = 9.5
OUTPUT_FILE = "output.mp4"


def get_size_mb(path):
    return os.path.getsize(path) / (1024 * 1024)


def compress(input_file, log):
    log("video selected. preparing compression ritual...")

    crf = 28

    while crf <= 40:
        log(f"trying CRF {crf}... please wait")

        result = subprocess.run(
            [
                "ffmpeg",
                "-i",
                input_file,
                "-vcodec",
                "libx264",
                "-crf",
                str(crf),
                "-preset",
                "fast",
                "-acodec",
                "aac",
                "-b:a",
                "96k",
                OUTPUT_FILE,
                "-y",
            ]
        )

        if result.returncode != 0:
            messagebox.showerror("FFMPEG ERROR", "it exploded 💀")
            log("ffmpeg gave up on life")
            return

        if not os.path.exists(OUTPUT_FILE):
            log("output disappeared into the void")
            return

        size = get_size_mb(OUTPUT_FILE)

        log(f"size: {size:.2f} MB")

        if size <= TARGET_SIZE_MB:
            messagebox.showinfo("SUCCESS", "discord accepted it 😌")
            log("done. upload time.")
            return

        crf += 2

    messagebox.showwarning("FAILURE", "file too powerful")
    log("mission failed")


# ---------------- GUI ---------------- #

input_file = None


def choose_file():
    global input_file

    input_file = filedialog.askopenfilename(
        title="Select Video File",
        filetypes=[
            ("Video Files", "*.mp4 *.mkv *.mov *.webm *.avi *.flv *.wmv"),
            ("All Files", "*.*"),
        ],
    )

    if input_file:
        file_label.config(text=os.path.basename(input_file))


def start():
    if not input_file:
        messagebox.showerror("NO FILE", "pick a video first 💀")
        return

    log_box.delete("1.0", tk.END)
    compress(input_file, log)


def log(text):
    log_box.insert(tk.END, text + "\n")
    log_box.see(tk.END)
    root.update()


# ---------------- WINDOW ---------------- #

root = tk.Tk()
root.title("Discord Shrinker™ (file picker edition)")
root.geometry("420x320")
root.configure(bg="lightgray")

tk.Label(root, text="SELECT A VIDEO TO SACRIFICE", bg="lightgray").pack(pady=5)

tk.Button(root, text="SELECT VIDEO FILE", command=choose_file).pack()

file_label = tk.Label(root, text="no file selected :(", fg="red", bg="lightgray")
file_label.pack(pady=5)

tk.Button(root, text="START COMPRESSION", command=start, fg="white", bg="black").pack(
    pady=10
)

log_box = tk.Text(root, height=10)
log_box.pack(fill="both", expand=True)

root.mainloop()
