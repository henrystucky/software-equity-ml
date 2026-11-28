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

# Directions in clockwise order: right, down, left, up
CLOCKWISE = [(CELL_SIZE, 0), (0, CELL_SIZE), (-CELL_SIZE, 0), (0, -CELL_SIZE)]

def get_random_food(snake):
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake:
            return (x, y)

class SnakeGame:
    def __init__(self, render=True):
        self.render = render
        if self.render:
            self.screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
            pygame.display.set_caption("Python Snake Game")
            self.clock = pygame.time.Clock()
            self.font = pygame.font.SysFont("arial", 24)
        self.reset()

    def reset(self):
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = (CELL_SIZE, 0)
        self.food = get_random_food(self.snake)
        self.score = 0

    def step(self, action):
        """Move the snake one square. action: 0 = straight, 1 = turn right, 2 = turn left.
        Returns (reward, done, score)."""
        # 1. Turn: right = one step clockwise, left = one step counter-clockwise
        idx = CLOCKWISE.index(self.direction)
        if action == 1:
            idx = (idx + 1) % 4
        elif action == 2:
            idx = (idx - 1) % 4
        self.direction = CLOCKWISE[idx]

        # 2. Work out where the head moves to
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])

        # 3. Death: hit a wall or itself
        if self.is_collision(new_head):
            return -10, True, self.score

        # 4. Move: add the new head; grow if we ate food, otherwise drop the tail
        self.snake.insert(0, new_head)
        reward = 0
        if new_head == self.food:
            self.score += 10
            reward = 10
            self.food = get_random_food(self.snake)
        else:
            self.snake.pop()

        # 5. Still alive
        return reward, False, self.score

    def is_collision(self, point):
        x, y = point
        hit_wall = not (0 <= x < WIDTH and 0 <= y < HEIGHT)
        return hit_wall or point in self.snake

    def get_state(self):
        head_x, head_y = self.snake[0]
        idx = CLOCKWISE.index(self.direction)
        dir_straight = CLOCKWISE[idx]
        dir_right = CLOCKWISE[(idx + 1) % 4]
        dir_left = CLOCKWISE[(idx - 1) % 4]

        point_straight = (head_x + dir_straight[0], head_y + dir_straight[1])
        point_right = (head_x + dir_right[0], head_y + dir_right[1])
        point_left = (head_x + dir_left[0], head_y + dir_left[1])

        state = (
            self.is_collision(point_straight),   # danger straight
            self.is_collision(point_right),
            self.is_collision(point_left),

            self.direction == CLOCKWISE[0],      # moving right
            self.direction == CLOCKWISE[1],
            self.direction == CLOCKWISE[2],
            self.direction == CLOCKWISE[3],
            self.food[0] < head_x,  #food is left
            self.food[0] > head_x,
            self.food[1] < head_y,
            self.food[1] > head_y
        )
        return state

    def draw(self):
        if not self.render:
            return  # training mode: skip drawing for speed

        self.screen.fill(BLACK)
        for x, y in self.snake:
            pygame.draw.rect(self.screen, GREEN, (PLAY_X + x, PLAY_Y + y, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(self.screen, RED, (PLAY_X + self.food[0], PLAY_Y + self.food[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(self.screen, WHITE, (PLAY_X - 2, PLAY_Y - 2, WIDTH + 4, HEIGHT + 4), 2)

        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (MARGIN, (TOP_BAR - score_text.get_height()) // 2))

        pygame.display.flip()


def main():
    game = SnakeGame()
    while True:
        action = 0  # straight unless a key is pressed
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    action = 1
                elif event.key == pygame.K_LEFT:
                    action = 2

        reward, done, score = game.step(action)
        game.draw()
        game.clock.tick(FPS)
        if done:
            game.reset()

if __name__ == "__main__":
    main()