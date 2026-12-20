# main.py
from game.cli import parse_args
from game.engine import GameEngine

if __name__ == '__main__':
    args = parse_args()

    print(f"Neon Pong запущен! Игрок: {args.player}, "
          f"сложность: {args.difficulty}, скорость: {args.speed}, "
          f"до победы: {args.score_to_win} очков.")
    print("Управление: Игрок 1 — W/S, Игрок 2 — ↑/↓")

    game = GameEngine(
        player=args.player,
        difficulty=args.difficulty,
        speed=args.speed,
        score_to_win=args.score_to_win
    )
    game.run()