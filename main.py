# initial setup
from tkinter import *
import pygame

pygame.init()
pygame.mixer.init()

sounds = [pygame.mixer.Sound(f"24-piano-keys/key{i+1}.mp3") for i in range(24)]
pressed_notes = set()

# user interface
window = Tk()
window.title("PyKeys")
window.config(background="#202020")
window.resizable(False, False)
window.iconbitmap("music_piano_icon_158279.ico")

display_label = Label(window, text="Press a key", foreground="#f8f4e3",
                      font=("Arial", 16, "bold"), background="#202020")
display_label.pack(pady=10)

canvas_width = 40 * 14
canvas_height = 300
canvas = Canvas(window, width=canvas_width, height=canvas_height)
canvas.pack()
chord_text = canvas.create_text(canvas_width // 2, 30, text="",
                                font=("Arial", 16, "bold"), fill="#f8f4e3")


def update_chord_display():
    if not pressed_notes:
        canvas.itemconfig(chord_text, text="")
        return
    notes = sorted(pressed_notes)
    names = [note_names[n % 12] for n in notes]

    display_label.config(text=" ".join(names))


key_bindings = {
    'a': 0, 'w': 1, 's': 2, 'e': 3, 'd': 4, 'f': 5, 't': 6,
    'g': 7, 'y': 8, 'h': 9, 'u': 10, 'j': 11, 'k': 12,
    'o': 13, 'l': 14, 'p': 15, ';': 16, 'Return': 17,
    '[': 18, 'z': 19, ']': 20, 'x': 21, '\\': 22, 'c': 23,
}

index_to_key = {v: k for k, v in key_bindings.items()}

# white keys
white_keys = []
white_key_width = 40
white_key_height = 300
white_key_sound_indices = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21, 23]

for i in range(14):
    x = i * white_key_width
    key = canvas.create_rectangle(x, 0, x + white_key_width, white_key_height,
                                  fill="#f8f4e3", outline="black")
    white_keys.append(key)

for i, key in enumerate(white_keys):
    x = i * white_key_width + white_key_width // 2
    y = white_key_height - 20
    index = white_key_sound_indices[i]

    if i in index_to_key:
        label = index_to_key[index]
        if label == "Return":
            label = "⏎"

        canvas.create_text(x, y, text=label, fill="#202020",
                           font=("Arial", 12, "bold"))

# black keys
black_keys = []
black_key_width = 25
black_key_height = 195
black_key_offsets = [0.7, 1.7, 3.7, 4.7, 5.7, 7.7, 8.7, 10.7, 11.7, 12.7]
black_key_sound_indices = [1, 3, 6, 8, 10, 13, 15, 18, 20, 22]

for i in range(10):
    x = black_key_offsets[i] * white_key_width
    key = canvas.create_rectangle(x, 0, x + black_key_width, black_key_height,
                                  fill="#202020", outline="black")
    black_keys.append(key)

for i, key in enumerate(black_keys):
    x = black_key_offsets[i] * white_key_width + black_key_width // 2
    y = black_key_height - 20
    index = black_key_sound_indices[i]

    if i in index_to_key:
        canvas.create_text(x, y, text=index_to_key[index],
                           fill="#f8f4e3", font=("Arial", 10, "bold"))

note_names = {
    0: "C", 1: "C#", 2: "D", 3: "D#", 4: "E", 5: "F",
    6: "F#", 7: "G", 8: "G#", 9: "A", 10: "A#", 11: "B",
    12: "C", 13: "C#", 14: "D", 15: "D#", 16: "E", 17: "F",
    18: "F#", 19: "G", 20: "G#", 21: "A", 22: "A#", 23: "B"
}

# interactivity


def play_note(note_index, key_id=None, is_black=False):
    sounds[note_index].stop()
    sounds[note_index].play()

    pressed_notes.add(note_index)
    update_chord_display()

    window.after(300, lambda: remove_note(note_index))

    if key_id is not None:
        original_color = "#202020" if is_black else "#f8f4e3"
        active_color = "#3c3c3c" if is_black else "#e8dbb8"

        canvas.itemconfig(key_id, fill=active_color)
        window.after(150, lambda: canvas.itemconfig(key_id, fill=original_color))


def remove_note(note_index):
    if note_index in pressed_notes:
        pressed_notes.remove(note_index)
        update_chord_display()


def on_keypress(event):
    key_char = event.keysym if event.keysym == "Return" else event.char.lower()

    if key_char in key_bindings:
        note_index = key_bindings[key_char]

        if note_index in white_key_sound_indices:
            i = white_key_sound_indices.index(note_index)
            key_id = white_keys[i]
            play_note(note_index, key_id=key_id, is_black=False)

        elif note_index in black_key_sound_indices:
            i = black_key_sound_indices.index(note_index)
            key_id = black_keys[i]
            play_note(note_index, key_id=key_id, is_black=True)

        else:
            play_note(note_index)


for i, key in enumerate(white_keys):
    def on_click(note_index=white_key_sound_indices[i], key_id=key):
        return lambda event: play_note(note_index, key_id=key_id, is_black=False)

    canvas.tag_bind(key, "<Button-1>", on_click())

for i, key in enumerate(black_keys):
    def on_click(note_index=black_key_sound_indices[i], key_id=key):
        return lambda event: play_note(note_index, key_id=key_id, is_black=True)

    canvas.tag_bind(key, "<Button-1>", on_click())

window.bind("<KeyPress>", on_keypress)

window.mainloop()
