import random
import time

NUMBER_LENGTH = 4

def generate_secret_number() -> str:
    """
    Vygeneruje tajné číslo o 4 číslicích s unikátními číslicemi.
    První číslice nikdy není nula.
    """
    digits = list('0123456789')
    first_digit = random.choice(digits[1:])
    digits.remove(first_digit)
    number = [first_digit]
    for _ in range(NUMBER_LENGTH - 1):
        digit = random.choice(digits)
        digits.remove(digit)
        number.append(digit)
    return ''.join(number)

def is_valid_guess(guess: str) -> bool:
    """
    Zkontroluje, zda je tip hráče platný:
    - má správnou délku
    - obsahuje pouze číslice
    - nezačíná nulou
    - všechny číslice jsou unikátní
    """
    if not guess.isdigit():
        print("Your guess must contain only digits.")
        return False
    if len(guess) != NUMBER_LENGTH:
        print(f"Your guess must be {NUMBER_LENGTH} digits long.")
        return False
    if guess[0] == '0':
        print("Your guess cannot start with zero.")
        return False
    if len(set(guess)) != NUMBER_LENGTH:
        print("Your guess cannot contain duplicate digits.")
        return False
    return True

def calculate_bulls_and_cows(secret: str, guess: str) -> tuple[int, int]:
    """
    Spočítá počet bullů a cowů pro daný tip.
    Bull = správná číslice na správné pozici
    Cow = správná číslice na špatné pozici
    """
    bulls = sum(s == g for s, g in zip(secret, guess))
    # Cows = celkový počet shodných číslic minus bullové
    cows = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - bulls
    return bulls, cows

def pluralize(count: int, singular: str, plural: str) -> str:
    """
    Vrátí správný tvar slova podle počtu (jednotné/množné číslo)
    """
    return singular if count == 1 else plural

def play_single_game() -> int:
    """
    Hraje jednu hru Bulls & Cows.
    Vrací počet tipů, které hráč použil.
    """
    print("Hi there!")
    print("-" * 47)
    print(f"I've generated a random {NUMBER_LENGTH}-digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-" * 47)

    secret_number = generate_secret_number()  # tajné číslo
    guesses = 0
    start_time = time.time()  # začátek měření času

    while True:
        print("Enter a number:")
        guess = input(">>> ").strip()
        if not is_valid_guess(guess):
            continue  # špatný vstup, znovu se ptáme

        guesses += 1
        bulls, cows = calculate_bulls_and_cows(secret_number, guess)

        if bulls == NUMBER_LENGTH:
            elapsed = int(time.time() - start_time)  # čas hry v sekundách
            print(f"Correct, you've guessed the right number in {guesses} guesses!")
            print("-" * 47)
            print("That's amazing!")
            print(f"It took you {elapsed} seconds.\n")
            return guesses
        else:
            # vypíše počet bullů a cowů
            print(
                f"{bulls} {pluralize(bulls, 'bull', 'bulls')}, "
                f"{cows} {pluralize(cows, 'cow', 'cows')}"
            )

def main():
    """
    Hlavní smyčka, umožňuje hrát více her a sleduje statistiky.
    """
    game_counts = []

    while True:
        guesses = play_single_game()
        game_counts.append(guesses)
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != 'y':
            total_games = len(game_counts)
            avg_guesses = sum(game_counts) / total_games
            print("\nGame statistics:")
            print(f"Total games played: {total_games}")
            print(
                f"Guesses per game: {'; '.join(str(g) for g in game_counts)}"
            )
            print(f"Average guesses: {avg_guesses:.2f}")
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()