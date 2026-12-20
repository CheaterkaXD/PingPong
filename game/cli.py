import argparse
import json
import os
from datetime import datetime


def parse_args():
    parser = argparse.ArgumentParser(description="Ping Pong")

    parser.add_argument(
        "--player", type=str, default="Player",
        help="Имя игрока (по умолчанию: Player)"
    )
    parser.add_argument(
        "--difficulty", type=str, default="normal",
        choices=["easy", "normal", "hard"],
        help="Уровень сложности: easy / normal / hard"
    )
    parser.add_argument(
        "--speed", type=int, default=4,
        help="Скорость мяча (целое число, по умолчанию 4)"
    )
    parser.add_argument(
        "--score_to_win", type=int, default=5,
        help="Сколько очков нужно для победы (по умолчанию 5)"
    )

    return parser.parse_args()


def apply_difficulty(difficulty):
    multipliers = {
        "easy": 0.7,
        "normal": 1.0,
        "hard": 1.5,
    }
    return multipliers.get(difficulty, 1.0)


def save_result(player_name, difficulty, score_left, score_right, winner):
    os.makedirs("results", exist_ok=True)
    path = os.path.join("results", "results.json")

    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, list):
                data = [data]
        except (json.JSONDecodeError, ValueError):
            data = []
    else:
        data = []

    record = {
        "player": player_name,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "difficulty": difficulty,
        "score_left": score_left,
        "score_right": score_right,
        "winner": winner,
    }
    data.append(record)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    return record