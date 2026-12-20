import pygame
from game.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    PADDLE_WIDTH, PADDLE_HEIGHT, PADDLE_OFFSET,
    BALL_SIZE, COLOR_BG, COLOR_TEXT, COLOR_LINE,
)
from game.entities import Paddle, Ball
from game.cli import apply_difficulty, save_result


class GameEngine:
    """Основной класс, управляющий игровым циклом."""

    def __init__(self, player="Player", difficulty="normal",
                 speed=4, score_to_win=5):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(f"Ping Pong — {player} ({difficulty})")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 40, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 22)

        self.player = player
        self.difficulty = difficulty
        self.score_to_win = score_to_win

        self.running = True
        self.score_left = 0
        self.score_right = 0

        self.paddle_left = Paddle(
            PADDLE_OFFSET,
            SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2
        )
        self.paddle_right = Paddle(
            SCREEN_WIDTH - PADDLE_OFFSET - PADDLE_WIDTH,
            SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2
        )
        self.ball = Ball(
            SCREEN_WIDTH // 2 - BALL_SIZE // 2,
            SCREEN_HEIGHT // 2 - BALL_SIZE // 2
        )

        mult = apply_difficulty(difficulty)
        self.ball.speed_x = speed * mult
        self.ball.speed_y = speed * mult
        self.ball.serve_delay = 60  # стартовая пауза перед первым вылетом

    def handle_events(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.paddle_left.move_up()
        if keys[pygame.K_s]:
            self.paddle_left.move_down()
        if keys[pygame.K_UP]:
            self.paddle_right.move_up()
        if keys[pygame.K_DOWN]:
            self.paddle_right.move_down()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update_logic(self):
        self.ball.update()

        if self.ball.rect.top <= 0 or self.ball.rect.bottom >= SCREEN_HEIGHT:
            self.ball.bounce_y()

        if self.ball.rect.colliderect(self.paddle_left.rect) and self.ball.speed_x < 0:
            self.ball.bounce_x()
        if self.ball.rect.colliderect(self.paddle_right.rect) and self.ball.speed_x > 0:
            self.ball.bounce_x()

        if self.ball.rect.right >= SCREEN_WIDTH:
            self.score_left += 1
            self._check_win()
            self.ball.reset()
        elif self.ball.rect.left <= 0:
            self.score_right += 1
            self._check_win()
            self.ball.reset()

    def _check_win(self):
        if self.score_left >= self.score_to_win or self.score_right >= self.score_to_win:
            self.running = False

    def draw(self):
        self.screen.fill(COLOR_BG)

        pygame.draw.aaline(
            self.screen, COLOR_LINE,
            (SCREEN_WIDTH // 2, 0),
            (SCREEN_WIDTH // 2, SCREEN_HEIGHT)
        )

        self.paddle_left.draw(self.screen)
        self.paddle_right.draw(self.screen)
        self.ball.draw(self.screen)

        score_text = self.font.render(
            f"{self.score_left}   {self.score_right}",
            True, COLOR_TEXT
        )
        self.screen.blit(
            score_text,
            (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 20)
        )

        if self.ball.serve_delay > 0:
            ready_text = self.small_font.render("Приготовься...", True, (255, 220, 120))
            self.screen.blit(
                ready_text,
                (SCREEN_WIDTH // 2 - ready_text.get_width() // 2, SCREEN_HEIGHT // 2 + 40)
            )

        info = self.small_font.render(
            f"Player: {self.player} | Difficulty: {self.difficulty} | To win: {self.score_to_win}",
            True, (180, 180, 180)
        )
        self.screen.blit(info, (20, SCREEN_HEIGHT - 35))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update_logic()
            self.draw()
            self.clock.tick(FPS)

        if self.score_left > self.score_right:
            winner = "Player 1"
        elif self.score_right > self.score_left:
            winner = "Player 2"
        else:
            winner = "Draw"

        save_result(
            self.player, self.difficulty,
            self.score_left, self.score_right, winner
        )
        print(f"Игра завершена! Победитель: {winner}. Результат сохранён в results/results.json")

        pygame.quit()