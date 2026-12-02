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
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((300, 400))
    pygame.display.set_caption("Song Player")
    art_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), playlist[0]["art"])
    masha = pygame.image.load(art_path).convert()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        pygame.display.flip()

    pygame.quit()



if __name__ == "__main__":
    main()









