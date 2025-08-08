
import pygame
import sys


def game_quit():
    pygame.quit()
    sys.exit()


class Settings:
    WINDOW_WIDTH = 1000
    WINDOW_HEIGHT = 700

    FPS = 120

    BACKGROUND_COLOR = (25, 25, 25)
    FONT_COLOR = (240, 240, 240)
