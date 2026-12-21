import unittest
import os
import json
import tempfile

from game.entities import Paddle, Ball
from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from game.cli import apply_difficulty, save_result


class TestGameLogic(unittest.TestCase):

    def test_paddle_top_boundary(self):
        paddle = Paddle(0, 0)
        paddle.move_up()
        self.assertEqual(paddle.rect.top, 0)

    def test_paddle_bottom_boundary(self):
        paddle = Paddle(0, 0)
        paddle.rect.bottom = SCREEN_HEIGHT
        paddle.move_down()
        self.assertEqual(paddle.rect.bottom, SCREEN_HEIGHT)

    def test_ball_bounce_x(self):
        ball = Ball(0, 0)
        initial = ball.speed_x
        ball.bounce_x()
        self.assertEqual(ball.speed_x, -initial)

    def test_ball_bounce_y(self):
        ball = Ball(0, 0)
        initial = ball.speed_y
        ball.bounce_y()
        self.assertEqual(ball.speed_y, -initial)

    def test_ball_reset_center(self):
        ball = Ball(0, 0)
        ball.reset()
        self.assertEqual(ball.rect.centerx, SCREEN_WIDTH // 2)
        self.assertEqual(ball.rect.centery, SCREEN_HEIGHT // 2)

    def test_apply_difficulty(self):
        self.assertAlmostEqual(apply_difficulty("easy"), 0.7)
        self.assertAlmostEqual(apply_difficulty("normal"), 1.0)
        self.assertAlmostEqual(apply_difficulty("hard"), 1.5)
        self.assertAlmostEqual(apply_difficulty("unknown"), 1.0)

    def test_save_result_creates_json(self):
        """Проверяем, что результат сохраняется в JSON."""
        with tempfile.TemporaryDirectory() as tmp:
            old_cwd = os.getcwd()
            os.chdir(tmp)
            try:
                save_result("TestPlayer", "normal", 5, 3, "Player 1")
                path = os.path.join("results", "results.json")
                self.assertTrue(os.path.exists(path))
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.assertEqual(len(data), 1)
                self.assertEqual(data[0]["player"], "TestPlayer")
                self.assertEqual(data[0]["winner"], "Player 1")
            finally:
                os.chdir(old_cwd)


if __name__ == '__main__':
    unittest.main()