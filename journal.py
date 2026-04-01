import pygame
import win32api
import win32con
import win32gui
import os
import sys

pressed_z = False
#inputs for when we're unfocused
from pynput import keyboard
def on_press(key):
    global pressed_z
    if str(key) == "'z'":
        pressed_z = True
listener = keyboard.Listener(on_press=on_press)
listener.start()

journal1 = pygame.image.load(os.path.join(sys.path[0], "journalPictures/first.png"), "r")
journal2 = pygame.image.load(os.path.join(sys.path[0], "journalPictures/second.png"), "r")
journal3 = pygame.image.load(os.path.join(sys.path[0], "journalPictures/third.png"), "r")
icon = pygame.image.load(os.path.join(sys.path[0], "journalPictures/cloverIcon.png"), "r")

#GO MY COPY PASTING POWERS
pygame.init()
screen = pygame.display.set_mode((800, 600)) # For borderless, use pygame.NOFRAME
pygame.display.set_caption("")
pygame.display.set_icon(icon)
running = True
green = (0, 255, 0)  # Transparency color
dark_red = (139, 0, 0)

# Create layered window
hwnd = pygame.display.get_wm_info()["window"]
win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE,
                       win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE) | win32con.WS_EX_LAYERED)
# Set window transparency color
win32gui.SetLayeredWindowAttributes(hwnd, win32api.RGB(*green), 0, win32con.LWA_COLORKEY)

current_journal = journal1

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if pressed_z:
        pressed_z = False
        if current_journal == journal1:
            current_journal = journal2
        elif current_journal == journal2:
            current_journal = journal3
        else:
            running = False

    
    screen.fill(green)  # Transparent background
    screen.blit(current_journal, (0, 0))
    pygame.display.update()
