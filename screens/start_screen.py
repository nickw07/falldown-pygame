
import pygame
from settings import game_quit


def start_screen(DISPLAY):
    while True:

        # load image
        start_screen_image = pygame.image.load(r"graphics/screen-images/start-screen.png").convert()
        DISPLAY.blit(start_screen_image, (0, 0))

        # start-screen game-loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    game_quit()
                if event.key == pygame.K_p:
                    return True

        # draw frame
        pygame.display.update()
