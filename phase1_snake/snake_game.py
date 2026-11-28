import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
FPS = 10

TOP_BAR = 50    # height of the score bar above the play area
MARGIN = 10     # gap around the play area
WINDOW_W = WIDTH + 2 * MARGIN
WINDOW_H = HEIGHT + TOP_BAR + MARGIN
PLAY_X, PLAY_Y = MARGIN, TOP_BAR   # top-left corner of the play area on screen

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
pygame.display.set_caption("Python Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

def get_random_food(snake):
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake:
            return (x, y)

def reset():
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL_SIZE, 0)
    food = get_random_food(snake)
    score = 0
    return snake, direction, food, score

def main():
    snake, direction, food, score = reset()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                    direction = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)

        new_head = (snake[0][0] + direction [0], snake[0][1] + direction[1])

        if (new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT or new_head in snake):
            snake, direction, food, score = reset()
            continue

        snake.insert(0, new_head)

        if new_head == food:
            score += 10
            food = get_random_food(snake)
        else:
            snake.pop()

        screen.fill(BLACK)
        for x, y in snake:
            pygame.draw.rect(screen, GREEN, (PLAY_X + x, PLAY_Y + y, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, RED, (PLAY_X + food[0], PLAY_Y + food[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, WHITE, (PLAY_X - 2, PLAY_Y - 2, WIDTH + 4, HEIGHT + 4), 2)

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (MARGIN, (TOP_BAR - score_text.get_height()) // 2))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()