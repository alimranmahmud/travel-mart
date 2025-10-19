# import customtkinter as ctk

# # Initialize app
# ctk.set_appearance_mode("light")
# ctk.set_default_color_theme("blue")

# app = ctk.CTk()
# app.title("Audio Player UI")
# app.geometry("400x180")

# # Time Labels and Progress Bar
# time_frame = ctk.CTkFrame(app, fg_color="transparent")
# time_frame.pack(pady=10, fill="x", padx=20)

# time_start = ctk.CTkLabel(time_frame, text="1:08")
# time_start.pack(side="left")

# progress = ctk.CTkSlider(time_frame, from_=0, to=100, number_of_steps=100, progress_color="blue")
# progress.set(25)  # example value
# progress.pack(side="left", expand=True, fill="x", padx=10)

# time_end = ctk.CTkLabel(time_frame, text="4:28")
# time_end.pack(side="left")

# # Control Buttons
# button_frame = ctk.CTkFrame(app, fg_color="transparent")
# button_frame.pack(pady=20)

# # Icons using emojis or placeholders
# icons = ["🔁", "⏮️", "⏪", "▶️", "⏩", "⏭️", "🔀"]
# for i, icon in enumerate(icons):
#     if i == 3:
#         play_button = ctk.CTkButton(button_frame, text=icon, width=40, height=40, corner_radius=10)
#         play_button.pack(side="left", padx=10)
#     else:
#         btn = ctk.CTkButton(button_frame, text=icon, width=30, height=30, corner_radius=5)
#         btn.pack(side="left", padx=5)

# app.mainloop()

import customtkinter as ctk

# Initialize customtkinter
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Audio Player UI")
app.geometry("420x230")

# Simulated audio duration (4 minutes 28 seconds)
duration = 268
current_time = 0
playing = False
repeat_mode = False
shuffle_mode = False

# Format seconds to mm:ss
def format_time(seconds):
    minutes = seconds // 60
    seconds = seconds % 60
    return f"{int(minutes)}:{int(seconds):02d}"

# UI: Time Labels + Slider
time_frame = ctk.CTkFrame(app, fg_color="transparent")
time_frame.pack(pady=10, fill="x", padx=20)

time_start = ctk.CTkLabel(time_frame, text="0:00")
time_start.pack(side="left")

progress = ctk.CTkSlider(time_frame, from_=0, to=duration, number_of_steps=duration, progress_color="blue")
progress.set(0)
progress.pack(side="left", expand=True, fill="x", padx=10)

time_end = ctk.CTkLabel(time_frame, text="4:28")
time_end.pack(side="left")

# UI: Button Row
button_frame = ctk.CTkFrame(app, fg_color="transparent")
button_frame.pack(pady=20)

# Button handlers
def toggle_repeat():
    global repeat_mode
    repeat_mode = not repeat_mode
    buttons[0].configure(fg_color="blue" if repeat_mode else "transparent")

def prev_track():
    global current_time
    current_time = 0
    progress.set(current_time)
    time_start.configure(text=format_time(current_time))

def rewind():
    global current_time
    current_time = max(0, current_time - 5)
    progress.set(current_time)
    time_start.configure(text=format_time(current_time))

def toggle_play():
    global playing
    playing = not playing
    buttons[3].configure(text="⏸️" if playing else "▶️")
    if playing:
        update_time()

def forward():
    global current_time
    current_time = min(duration, current_time + 5)
    progress.set(current_time)
    time_start.configure(text=format_time(current_time))

def next_track():
    global current_time
    current_time = duration
    progress.set(current_time)
    time_start.configure(text=format_time(current_time))

def toggle_shuffle():
    global shuffle_mode
    shuffle_mode = not shuffle_mode
    buttons[6].configure(fg_color="blue" if shuffle_mode else "transparent")

# Playback update loop
def update_time():
    global current_time
    if playing and current_time < duration:
        current_time += 1
        progress.set(current_time)
        time_start.configure(text=format_time(current_time))
        app.after(1000, update_time)
    elif current_time >= duration:
        if repeat_mode:
            current_time = 0
            progress.set(current_time)
            time_start.configure(text=format_time(current_time))
            app.after(1000, update_time)

# Button creation
icons = ["🔁", "⏮️", "⏪", "▶️", "⏩", "⏭️", "🔀"]
commands = [toggle_repeat, prev_track, rewind, toggle_play, forward, next_track, toggle_shuffle]
buttons = []

for i, (icon, cmd) in enumerate(zip(icons, commands)):
    if i == 3:
        btn = ctk.CTkButton(button_frame, text=icon, width=40, height=40, corner_radius=10, command=cmd)
    else:
        btn = ctk.CTkButton(button_frame, text=icon, width=30, height=30, corner_radius=5, command=cmd)
    btn.pack(side="left", padx=5)
    buttons.append(btn)

app.mainloop()

