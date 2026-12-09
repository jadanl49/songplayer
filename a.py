import pygame
from PIL import Image, ImageTk
import tkinter as tk

window = tk.Tk()
window.geometry("600x400")
window.title("Song player")

pygame.mixer.init()

def songclick():
    pygame.mixer.music.load("Die For You.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(10)

    pic = Image.open("WeekndAlbum.jpg")
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)

    img_store = tk.Label(window, image=img, bg = "white")
    img_store.pack(fill = "both", expand = "True")
    img_store.image = img

    button_row = tk.Frame(window)
    button_row.pack(pady=10)

    tk.Button(button_row, text="Continue", command = play_song).pack(side="bottom", padx=5)
    tk.Button(button_row, text="Pause", command = pause_song).pack(side= "bottom", padx=5)
    
def songbutton():
    pygame.mixer.music.load("Starboy.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(10)

    pic = Image.open("WeekndAlbum.jpg")
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)

    img_store = tk.Label(window, image=img, bg = "white")
    img_store.pack(fill = "both", expand = "True")
    img_store.image = img

    button_row = tk.Frame(window)
    button_row.pack(pady=10)

    tk.Button(button_row, text="Continue", command = play_song).pack(side="bottom", padx=5)
    tk.Button(button_row, text="Pause", command = pause_song).pack(side= "bottom", padx=5)


def pause_song():
    pygame.mixer.music.pause()
def play_song():
    pygame.mixer.music.unpause()

bu_row = tk.Frame(window)
bu_row.pack(pady=10)

tk.Button(bu_row, text="Die For You - The Weeknd", command = songclick).pack(side="top", padx=5)
tk.Button(bu_row, text="Starboy - The Weeknd", command = songbutton).pack(side="top", padx=5)

tk.Label(window, bg = "white").pack(fill = "both")

window.mainloop()