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


window = tk.Tk()
window.geometry("600x600")
window.title("Song player")

def py():
    pygame.mixer.music.load("Die For You.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)



pygame.init()
pygame.mixer.init()
for i in range(len(playlist)):
    print(playlist[i]["title"])

found = False
choice = input("What song do you want to start with?")

for i in range(len(playlist)):
    if choice in playlist[i]["title"]:
        pygame.mixer.music.load(playlist[i]["file"])
        pygame.mixer.music.play(1)
        im = Image.open(playlist[i]["art"])
        im.show()
        found = True
        song = i
if found == False:
    print(f"No song was found with the name: {choice}")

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


