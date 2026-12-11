import pygame, os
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

def main():



    pygame.mixer.init()
    screen = pygame.display.set_mode((300, 400))
    pygame.display.set_caption("Song Player")
    window = tk.Tk()
    tk.Label(window, bg = "white").pack(fill = "both")


    running = True
    while running:

        pygame.mixer.music.load("song1.mp3")
        pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
        pygame.mixer.music.set_volume(10)







        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        pygame.display.flip()

    pygame.quit()



if __name__ == "__main__":
    main()