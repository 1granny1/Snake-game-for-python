import pygame
import random
import sys

pygame.init()

WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (220, 0, 0)
WHITE = (255, 255, 255)

BLOCK = 20

font = pygame.font.SysFont(None, 35)


def draw_snake(snake):

    for block in snake:
        pygame.draw.rect(screen, GREEN, [block[0], block[1], BLOCK, BLOCK])


def message(text, color, y):

    img = font.render(text, True, color)
    rect = img.get_rect(center=(WIDTH // 2, y))
    screen.blit(img, rect)


def game():

    snake = []

    snake.append([WIDTH // 2, HEIGHT // 2])

    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = 0
    y_change = 0

    length = 1

    food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

    game_over = False
    game_close = False

    while not game_over:

        while game_close:

            screen.fill(BLACK)

            message("Game Over", RED, 140)

            message("Press C to Play Again", WHITE, 190)

            message("Press Q to Quit", WHITE, 230)

            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()

                    if event.key == pygame.K_c:
                        game()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x_change = -BLOCK
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = BLOCK
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -BLOCK
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = BLOCK
                    x_change = 0

        x += x_change
        y += y_change

        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        screen.fill(BLACK)

        pygame.draw.rect(screen, RED, [food_x, food_y, BLOCK, BLOCK])

        snake_head = []
        snake_head.append(x)
        snake_head.append(y)

        snake.append(snake_head)

        if len(snake) > length:
            del snake[0]

        for block in snake[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake)

          if x == food_x and y == food_y:

            food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
            food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

            length += 1

        score = font.render("Score: " + str(length - 1), True, WHITE)

        screen.blit(score, (10, 10))

        pygame.display.update()

        clock.tick(10)

    pygame.quit()

    sys.exit()


game()
