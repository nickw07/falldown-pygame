
import pygame
from settings import Settings, game_quit


def end_screen(DISPLAY, score):
    while True:

        # load image
        end_screen_image = pygame.image.load(r"graphics/screen-images/end-screen.png").convert()
        DISPLAY.blit(end_screen_image, (0, 0))

        # create score text
        font = pygame.font.Font(r"graphics/D-DINCondensed-Bold.ttf", 60)
        score_text_surf = font.render(str(score), True, Settings.FONT_COLOR)
        score_text_rect = score_text_surf.get_rect()
        score_text_rect.center = (360, 350)

        # display final score
        DISPLAY.blit(score_text_surf, score_text_rect)

        # end-screen game-loop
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
