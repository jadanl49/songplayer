import pygame
import tkinter as tk
from PIL import Image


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
        "album": "CHINESESPY ",
        "file": "songs/song3.mp3",
        "art": "art/song3.png",
    },
]  


window = tk.Tk()
window.geometry("600x600")
window.title("Song player")

pygame.init()
pygame.mixer.init()


""" def prep():
    pygame.mixer.music.load("song1.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)

    masha = Image.open("song1.jpg")
    masha = masha.resize((250, 250))
 """




def main():
  
    screen = pygame.display.set_mode((300, 400))
    pygame.display.set_caption("Song Player")
    window = tk.Tk()
    tk.Label(window, bg = "white").pack(fill = "both")


    running = True
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        pygame.display.flip()

    pygame.quit()



if __name__ == "__main__":
    main()


import pygame
from PIL import Image, ImageTk
import tkinter as tk

window = tk.Tk()
window.geometry("600x600")
window.title("Song player")

pygame.mixer.init()
img_store = tk.Label(window, bg = "white")
img_store.pack(fill = "both", expand = "True")
def songclick():
    pygame.mixer.music.load("Die For You.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(10)

    pic = Image.open("WeekndAlbum.jpg")
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img



def songbutton():
    pygame.mixer.music.load("Starboy.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(10)

    pic = Image.open("WeekndAlbum.jpg")
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img




def songhook():
    pygame.mixer.music.load("Save Your Tears.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(10)

    pic = Image.open("The_Weeknd_cover.png")
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img





def pause_song():
    pygame.mixer.music.pause()
def play_song():
    pygame.mixer.music.unpause()

bu_row = tk.Frame(window)
bu_row.pack(pady=10)
tk.Button(bu_row, text="Continue", command = play_song).pack(side="bottom", padx=5)
tk.Button(bu_row, text="Pause", command = pause_song).pack(side= "bottom", padx=5)

tk.Button(bu_row, text="Die For You - The Weeknd", command = songclick).pack(side="top", padx=5)
tk.Button(bu_row, text="Starboy - The Weeknd", command = songbutton).pack(side="top", padx=5)
tk.Button(bu_row, text="Save Your Tears - The Weeknd", command = songhook).pack(side="top", padx=5)
tk.Label(window, bg = "white").pack(fill = "both")

window.mainloop()