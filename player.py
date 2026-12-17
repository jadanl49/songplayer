import os
import pygame
from PIL import Image, ImageTk
import tkinter as tk

folder = os.path.dirname(os.path.abspath(__file__))

window = tk.Tk()
window.geometry("400x620")
window.title("Song player")

pygame.mixer.init()
img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)

current_song = 0
songs = [
    ("songs/song1.mp3", "art/song1.jpg", (250, 250)),
    ("songs/song2.mp3", "art/song2.jpg", (250, 250)),
    ("songs/song3.mp3", "art/song3.jpg", (350, 250))
]

def pause_song():
    pygame.mixer.music.pause()
def play_song(): 
    pygame.mixer.music.unpause()

def song1():
    pygame.mixer.music.load(os.path.join(folder, "songs/song1.mp3"))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)  
    pic = Image.open(os.path.join(folder, "art/song1.jpg"))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img
    current_song +=1
def song2():
    pygame.mixer.music.load(os.path.join(folder, "songs/song2.mp3"))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)
    pic = Image.open(os.path.join(folder, "art/song2.jpg"))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img
    current_song +=1
def song3():
    pygame.mixer.music.load(os.path.join(folder, "songs/song3.mp3"))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)
    pic = Image.open(os.path.join(folder, "art/song3.jpg"))
    pic = pic.resize((350, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img
    current_song+=1
def skip():
    pygame.mixer.music.load(os.path.join(folder, [current_song]))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)
    pic = Image.open(os.path.join(folder, [current_song]))
    pic = pic.resize((350, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img
    current_song+=1


bu_row = tk.Frame(window)
bu_row.pack(pady=10)
tk.Button(bu_row, text="MASHA FUNK - MASHA", command=song1).pack(side="top")
tk.Button(bu_row, text="OLD TOWN ROAD - LIL NAS X", command=song2).pack(side="top")
tk.Button(bu_row, text="JENSEN HUANG PHONK - MRLEATHERJACKET^3", command=song3).pack(side="top")
tk.Button(bu_row, text="Pause", command=pause_song).pack(side="top", padx=5)
tk.Button(bu_row, text="Continue", command=play_song).pack(side="top", padx=5)
tk.Button(bu_row, text="Skip", command=skip).pack(side="top")

window.mainloop()