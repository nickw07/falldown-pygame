
import pygame
import os


class Player(pygame.sprite.Sprite):
    def __init__(self, group, WINDOW_WIDTH, WINDOW_HEIGHT):
        super().__init__(group)

        # value transfer
        self.WINDOW_WIDTH = WINDOW_WIDTH
        self.WINDOW_HEIGHT = WINDOW_HEIGHT

        # sprite creation
        # image
        self.import_assets()
        self.frame_index = 0
        self.status = "left"
        self.image = pygame.image.load("graphics/player-images/left/0.png").convert_alpha()
        self.rect = self.image.get_rect(midbottom=(self.WINDOW_WIDTH/2, self.WINDOW_HEIGHT-5))

        # float based movement
        self.pos = pygame.math.Vector2(self.rect.topleft)
        self.direction = pygame.math.Vector2()
        self.speed = 550

    def import_assets(self):
        self.animations = {}
        for index, folder in enumerate(os.walk(r"graphics/player-images")):
            if index == 0:
                for name in folder[1]:
                    self.animations[name] = []
            else:
                for file_name in folder[2]:
                    path = folder[0].replace("\\", "/") + "/" + file_name
                    surf = pygame.image.load(path).convert_alpha()
                    key = folder[0].split("\\")[1]
                    self.animations[key].append(surf)

    def input(self):
        pressed_key = pygame.key.get_pressed()

        # horizontal movement
        if pressed_key[pygame.K_a] or pressed_key[pygame.K_LEFT]:
            self.direction.x = -1
            self.status = "left"
        elif pressed_key[pygame.K_d] or pressed_key[pygame.K_RIGHT]:
            self.direction.x = 1
            self.status = "right"
        else:
            # do not move
            self.direction.x = 0

    def move(self, dt):
        self.pos += self.direction * self.speed * dt

        # limit movement
        if self.pos.x < 0:
            self.pos.x = 0
        elif self.pos.x + self.rect.width > self.WINDOW_WIDTH:
            self.pos.x = self.WINDOW_WIDTH - self.rect.width

        # update rect
        self.rect.topleft = round(self.pos.x), round(self.pos.y)

    def animate(self, dt):
        current_animation = self.animations[self.status]

        if self.direction.magnitude() != 0:
            self.frame_index += 10 * dt
            if self.frame_index >= len(current_animation):
                self.frame_index = 0
        else:
            self.frame_index = 0
        self.image = current_animation[(int(self.frame_index))]

    def update(self, dt):
        self.input()
        self.move(dt)
        self.animate(dt)
