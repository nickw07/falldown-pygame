import pygame
import random

from settings import Settings


def load_obstacle_image(obstacle_images, current_image_index):
    return obstacle_images[current_image_index]


class Obstacle:
    def __init__(self, DISPLAY, WINDOW_HEIGHT, current_obstacle_number, image, player_rect):

        # value transfer
        self.DISPLAY = DISPLAY
        self.WINDOW_HEIGHT = WINDOW_HEIGHT

        # loading current image + creating surface from it
        self.image = image
        self.surf = pygame.image.load(self.image).convert_alpha()

        self.gap_width = 100

        # accessing player-images rect for collision
        self.player_rect = player_rect

        # obstacle labeling
        self.font = pygame.font.Font("graphics/D-DINCondensed-Bold.ttf", 35)
        self.obstacle_number = current_obstacle_number

        # random obstacle starting positions
        # left rect
        self.left_start_x = random.randint(-855, -45)
        self.left_start_y = 0
        # right rect
        self.right_start_x = self.left_start_x + (self.surf.get_width() + self.gap_width)
        self.right_start_y = 0

        # creating obstacle rects with gap
        self.left_rect = self.surf.get_rect(bottomleft=(self.left_start_x, self.left_start_y))
        self.right_rect = self.surf.get_rect(bottomleft=(self.right_start_x, self.right_start_y))

        # float based movement
        self.left_rect_pos = pygame.math.Vector2(self.left_rect.topleft)
        self.right_rect_pos = pygame.math.Vector2(self.right_rect.topleft)
        self.direction = pygame.math.Vector2(0, 1)
        self.speed = 275

    def draw(self):
        self.DISPLAY.blit(self.surf, self.left_rect)
        self.DISPLAY.blit(self.surf, self.right_rect)

        # draw score on left rect
        number_text_surf = self.font.render(str(self.obstacle_number), True, Settings.FONT_COLOR)
        number_text_rect = number_text_surf.get_rect()
        number_text_rect.midright = (self.left_rect.right-15, self.left_rect.centery)

        self.DISPLAY.blit(number_text_surf, number_text_rect)

    def move(self, dt):
        self.left_rect_pos += self.direction * self.speed * dt
        self.right_rect_pos += self.direction * self.speed * dt

        self.left_rect.topleft = (round(self.left_rect_pos.x), round(self.left_rect_pos.y))
        self.right_rect.topleft = (round(self.right_rect_pos.x), round(self.right_rect_pos.y))

    def collision(self):
        return self.left_rect.colliderect(self.player_rect) or self.right_rect.colliderect(self.player_rect)

    def out_of_screen(self):
        return self.left_rect_pos.y > self.WINDOW_HEIGHT

    def update(self, dt):
        self.move(dt)
