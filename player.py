import os
import tkinter as tk
import pygame
from PIL import Image, ImageTk


playlist = [
    {
        "title": "MASHA FUNK",
        "artist": "MASHA",
        "album": "MASHABOMBASTICPHONKCOLLETION",
        "file": "songs/song1.mp3",
        "art": "art/song1.jpg",
    },
    {
        "title": "OLD TOWN ROAD",
        "artist": "LIL NAS X",
        "album": "7",
        "file": "songs/song2.mp3",
        "art": "art/song2.jpg",
    },
    {
        "title": "JENSEN HUANG PHONK",
        "artist": "MRLEATHERJACKET^3",
        "album": "CHINESESPY",
        "file": "songs/song3.mp3",
        "art": "art/song3.png",
    },
    {
        "title": "Die For You",
        "artist": "The Weeknd",
        "album": "Weeknd Album",
        "file": "Die For You.mp3",
        "art": "WeekndAlbum.jpg",
    },
    {
        "title": "Starboy",
        "artist": "The Weeknd",
        "album": "Weeknd Album",
        "file": "Starboy.mp3",
        "art": "WeekndAlbum.jpg",
    },
    {
        "title": "Save Your Tears",
        "artist": "The Weeknd",
        "album": "After Hours",
        "file": "Save Your Tears.mp3",
        "art": "The_Weeknd_cover.png",
    },
]


pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_volume(0.5)

window = tk.Tk()
window.geometry("600x600")
window.title("Song player")

img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)

def pause_song():
    pygame.mixer.music.pause()


def play_song():
    pygame.mixer.music.unpause()


button_row = tk.Frame(window)
button_row.pack(pady=10)
tk.Button(button_row, text="Pause", command=pause_song).pack(side="left", padx=5)
tk.Button(button_row, text="Play", command=play_song).pack(side="left", padx=5)

bu_row = tk.Frame(window)
bu_row.pack(pady=10)
tk.Button(bu_row, text="Continue", command = play_song).pack(side="bottom", padx=5)
tk.Button(bu_row, text="Pause", command = pause_song).pack(side= "bottom", padx=5)

tk.Button(bu_row, text="Die For You - The Weeknd", command = [play_song]).pack(side="top", padx=5)




def exit():
    pygame.mixer.music.stop()
    pygame.quit()
    window.destroy()



