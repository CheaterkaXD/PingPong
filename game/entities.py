import pygame
from game.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    PADDLE_WIDTH, PADDLE_HEIGHT, PADDLE_SPEED,
    BALL_SIZE, BALL_SPEED_X, BALL_SPEED_Y,
    COLOR_PADDLE, COLOR_BALL, SERVE_DELAY_FRAMES,
)


class Paddle:
    """Ракетка игрока."""

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.speed = PADDLE_SPEED

    def move_up(self):
        self.rect.y -= self.speed
        if self.rect.top < 0:
            self.rect.top = 0

    def move_down(self):
        self.rect.y += self.speed
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

    def draw(self, screen):
        pygame.draw.rect(screen, COLOR_PADDLE, self.rect)


class Ball:
    """Мяч с задержкой перед вылетом после гола."""

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, BALL_SIZE, BALL_SIZE)
        self.speed_x = BALL_SPEED_X
        self.speed_y = BALL_SPEED_Y
        self.serve_delay = 0

    def update(self):
        if self.serve_delay > 0:
            self.serve_delay -= 1
            return
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

    def bounce_y(self):
        self.speed_y *= -1

    def bounce_x(self):
        self.speed_x *= -1

    def reset(self):
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.speed_x *= -1
        self.speed_y = BALL_SPEED_Y if self.speed_y > 0 else -BALL_SPEED_Y
        self.serve_delay = SERVE_DELAY_FRAMES

    def draw(self, screen):
        pygame.draw.ellipse(screen, COLOR_BALL, self.rect)