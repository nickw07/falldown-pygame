
import pygame

from settings import Settings, game_quit

from sprites.player import Player
from sprites.obstacle import Obstacle, load_obstacle_image

from screens.start_screen import start_screen
from screens.end_screen import end_screen


def main():
    # initiate game
    pygame.init()

    DISPLAY = pygame.display.set_mode((Settings.WINDOW_WIDTH, Settings.WINDOW_HEIGHT))
    pygame.display.set_caption("Fall Down")

    clock = pygame.time.Clock()

    # start-screen / game / end-screen cycle
    first_start = True
    while True:
        # display start-screen
        if first_start:
            start_screen(DISPLAY)
            first_start = False

        # run game
        game_over, score = run_game(Settings.WINDOW_WIDTH, Settings.WINDOW_HEIGHT, DISPLAY, clock, Settings.FPS, Settings.BACKGROUND_COLOR)

        if game_over:
            # display end-screen
            repeat = end_screen(DISPLAY, score)
            if not repeat:
                break


def run_game(WINDOW_WIDTH, WINDOW_HEIGHT, DISPLAY, clock, FPS, BACKGROUND_COLOR):

    # obstacle setup
    obstacle_timer = pygame.event.custom_type()
    pygame.time.set_timer(obstacle_timer, 2000)
    obstacle_number = 0
    score = 0

    obstacle_images = [r"graphics/obstacle-images/obstacle-blue.png",
                       r"graphics/obstacle-images/obstacle-purple.png",
                       r"graphics/obstacle-images/obstacle-rose.png"]

    # sprite storing
    player_group = pygame.sprite.GroupSingle()
    obstacle_list = []

    # sprite creation
    player = Player(player_group, WINDOW_WIDTH, WINDOW_HEIGHT)

    # game-loop
    running = True
    while running:

        # event-loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    game_quit()

            # create new obstacle
            if event.type == obstacle_timer:
                obstacle_number += 1
                # load current image / change image every 6th block
                current_image_index = ((obstacle_number - 1) // 5) % len(obstacle_images)
                obstacle_image = load_obstacle_image(obstacle_images, current_image_index)

                # create random obstacle
                obstacle = Obstacle(DISPLAY, WINDOW_HEIGHT, obstacle_number, obstacle_image, player.rect)
                obstacle_list.append(obstacle)

        # frame-rate capp + delta-time
        dt = clock.tick() / 1000  # insert FPS here if desired

        DISPLAY.fill(BACKGROUND_COLOR)

        # sprite updating
        player_group.update(dt)

        for obstacle in obstacle_list:
            obstacle.update(dt)

        # player-obstacle collision
        for obstacle in obstacle_list:
            game_over = obstacle.collision()
            if game_over:
                return True, score

        # sprite drawing
        player_group.draw(DISPLAY)

        for obstacle in obstacle_list:
            obstacle.draw()

        # deleting obstacle + incrementing score
        for obstacle in obstacle_list:
            if obstacle.out_of_screen():
                obstacle_list.remove(obstacle)
                score += 1

        # draw final frame
        pygame.display.update()
