import random
import os
from typing import List, Set

MAX_ATTEMPTS = 6
WORDS = [
    "ПРОГРАММИРОВАНИЕ", "АЛГОРИТМ", "КОМПЬЮТЕР", "ВИСЕЛИЦА", 
    "СТУДЕНТ", "УНИВЕРСИТЕТ", "ЛЕКЦИЯ", "ПРАКТИКА", 
    "ПИТОН", "КОД", "ФУНКЦИЯ", "ПЕРЕМЕННАЯ", "ЦИКЛ", 
    "УСЛОВИЕ", "СПИСОК", "СЛОВАРЬ", "МНОЖЕСТВО"
]

stats = {
    "games_played": 0,
    "games_won": 0,
    "total_score": 0,
    "best_score": 0
}

def main():
    print("Добро пожаловать в игру 'Виселица'!")
    print("Попробуйте угадать слово по буквам.")
    
    global stats
    
    while True:
        secret_word = choose_random_word(WORDS)
        guessed_letters = set()
        attempts_left = MAX_ATTEMPTS
        game_won = False
        first_turn = True

        while attempts_left > 0:
            if not first_turn:
                clear_console()
            else:
                first_turn = False
                    
            print(f"Попыток осталось: {attempts_left}")
            draw_gallows(attempts_left)
            print("\nСлово: " + get_masked_word(secret_word, guessed_letters))
            print("Использованные буквы: " + ", ".join(sorted(guessed_letters)))

            guess = get_user_guess(guessed_letters)
            guessed_letters.add(guess)

            if guess not in secret_word:
                print(f"Буквы {guess} нет в слове!")
                attempts_left -= 1
            else:
                print(f"Отлично! Буква {guess} есть в слове!")
            
            input("\nНажмите Enter чтобы продолжить...")
            

            if check_win(secret_word, guessed_letters):
                game_won = True
                break
        
        clear_console()
        if game_won:
            print("Поздравляем! Вы выиграли!")
            print(f"Загаданное слово: {secret_word}")
            score = calculate_score(secret_word, MAX_ATTEMPTS - attempts_left)
            print(f"Ваш счет: {score}")
            update_stats(True, score)
        else:
            print("К сожалению, вы проиграли.")
            print(f"Загаданное слово: {secret_word}")
            update_stats(False, 0)
            draw_gallows(0)
        
        show_stats()
        
        play_again = input("\nХотите сыграть еще раз? (да/нет): ").lower()
        if play_again not in ['да', 'д', 'yes', 'y']:
            print("Спасибо за игру!")
            break

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def choose_random_word(word_list: List[str]) -> str:
    return random.choice(word_list)

def get_masked_word(secret_word: str, guessed_letters: Set[str]) -> str:
    return " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)

def draw_gallows(attempts_left: int):
    stages = [
        """
         --------
         |      |
         |      
         |      
         |      
         |     
         -
        """,
        """
         --------
         |      |
         |      O
         |      
         |      
         |     
         -
        """,
        """
         --------
         |      |
         |      O
         |     \\|
         |      
         |     
         -
        """,
        """
         --------
         |      |
         |      O
         |     \\|/
         |      
         |     
         -
        """,
        """
         --------
         |      |
         |      O
         |     \\|/
         |      |
         |      
         -
        """,
        """
         --------
         |      |
         |      O
         |     \\|/
         |      |
         |     / 
         -
        """,
        """
         --------
         |      |
         |      O
         |     \\|/
         |      |
         |     / \\
         -
        """
    ]
    print(stages[MAX_ATTEMPTS - attempts_left])
    

def get_user_guess(guessed_letters: Set[str]) -> str:
    while True:
        guess = input("Введите букву: ").strip().upper()
        if len(guess) != 1 or not guess.isalpha():
            print("Введите одну букву!")
            continue
        if guess in guessed_letters:
            print("Вы уже вводили эту букву!")
            continue
        return guess

def check_win(secret_word: str, guessed_letters: Set[str]) -> bool:
    return all(letter in guessed_letters for letter in secret_word)

def calculate_score(secret_word: str, attempts_used: int) -> int:
    base = len(secret_word) * 10
    mistake = attempts_used * 2
    return max(0, base - mistake)

def update_stats(won: bool, score: int):
    global stats
    stats["games_played"] += 1
    if won:
        stats["games_won"] += 1
        stats["total_score"] += score
        if score > stats["best_score"]:
            stats["best_score"] = score

def show_stats():
    global stats
    games = stats["games_played"]
    wins = stats["games_won"]
    win_percentage = (wins / games * 100) if games > 0 else 0
    average_score = (stats["total_score"] / wins) if wins > 0 else 0
    
    print("\n=== Статистика ===")
    print(f"Всего игр: {games}")
    print(f"Побед: {wins} ({win_percentage:.1f}%)")
    print(f"Лучший счет: {stats['best_score']}")
    if wins > 0:
        print(f"Средний счет: {average_score:.1f}")

if __name__ == "__main__":
    main()