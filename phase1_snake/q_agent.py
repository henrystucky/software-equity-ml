import random
from collections import defaultdict

import matplotlib.pyplot as plt
import pygame

from snake_game import SnakeGame, FPS


class QAgent:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=1.0, epsilon_decay=0.995, epsilon_min=0.01):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.epsilon_min = epsilon_min
        # Q-table: state -> [value of straight, value of right, value of left]
        # defaultdict gives any new, unseen state [0, 0, 0] automatically
        self.q = defaultdict(lambda: [0.0, 0.0, 0.0])

    def choose_action(self, state):
        # Explore: with probability epsilon, pick a random move
        if random.random() < self.epsilon:
            return random.randrange(3)
        # Exploit: pick the move with the highest learned value
        values = self.q[state]
        return values.index(max(values))

    def learn(self, state, action, reward, next_state, done):
        # 1. Target: reward now, plus the discounted value of the best next move
        if done:
            target = reward  # snake died, so there's no future
        else:
            target = reward + self.gamma * max(self.q[next_state])

        # 2. Move the old estimate part of the way toward the target
        old = self.q[state][action]
        self.q[state][action] = old + self.alpha * (target - old)

    def decay_epsilon(self):
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)


def train(num_games=2000):
    game = SnakeGame(render=False)   # no window, which makes training fast
    agent = QAgent()
    scores = []

    for game_num in range(1, num_games + 1):
        game.reset()
        state = game.get_state()
        steps_since_food = 0

        while True:
            action = agent.choose_action(state)
            reward, done, score = game.step(action)
            next_state = game.get_state()

            # Stop endless looping: too long without food counts as dying
            steps_since_food = 0 if reward > 0 else steps_since_food + 1
            if steps_since_food > 200:
                reward, done = -10, True

            agent.learn(state, action, reward, next_state, done)
            state = next_state
            if done:
                break

        agent.decay_epsilon()
        scores.append(score)
        if game_num % 100 == 0:
            avg = sum(scores[-100:]) / 100
            print(f"Game {game_num}: avg score (last 100) = {avg:.1f}, "
                  f"epsilon = {agent.epsilon:.3f}, states seen = {len(agent.q)}")

    return agent, scores


def plot_scores(scores):
    plt.plot(scores, alpha=0.3, label="Score")
    window = 100
    moving_avg = [sum(scores[max(0, i - window + 1):i + 1]) / min(i + 1, window) for i in range(len(scores))]
    plt.plot(moving_avg, label=f"{window}-game average")
    plt.xlabel("Game")
    plt.ylabel("Score")
    plt.title("Q-learning agent: Snake")
    plt.legend()
    plt.show()


def watch(agent, games=3):
    agent.epsilon = 0   # no random moves, best play only
    game = SnakeGame(render=True)
    for _ in range(games):
        game.reset()
        done = False
        steps_since_food = 0
        while not done and steps_since_food <= 200:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
            action = agent.choose_action(game.get_state())
            reward, done, score = game.step(action)
            steps_since_food = 0 if reward > 0 else steps_since_food + 1
            game.draw()
            game.clock.tick(FPS * 2)
        print("Watched game score:", score)


if __name__ == "__main__":
    agent, scores = train()
    plot_scores(scores)
    watch(agent)