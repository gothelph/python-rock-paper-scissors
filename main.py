"""Сыграть с компьютером в камень, ножницы, бумагу."""

import random

BEATS = {"камень": "ножницы", "ножницы": "бумага", "бумага": "камень"}


def main() -> None:
    player_wins = computer_wins = 0
    print("Игра до трёх побед. Введите камень, ножницы, бумага или q.")
    while max(player_wins, computer_wins) < 3:
        player = input("Ваш ход: ").strip().casefold()
        if player == "q":
            return
        if player not in BEATS:
            print("Выберите камень, ножницы или бумагу.")
            continue
        computer = random.choice(tuple(BEATS))
        print(f"Ход компьютера: {computer}.")
        if player == computer:
            print("Ничья.")
        elif BEATS[player] == computer:
            player_wins += 1
            print("Вы выиграли раунд.")
        else:
            computer_wins += 1
            print("Компьютер выиграл раунд.")
        print(f"Счёт: {player_wins}:{computer_wins}")
    print("Вы победили!" if player_wins == 3 else "Компьютер победил.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nИгра завершена.")
