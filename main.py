"""Main script to run the quiz.

Calls the relevant functions required for a user to play the quiz.
"""

from player import main_menu, welcome_player
from quiz import ask_questions, generate_questions, select_continent


def main() -> None:
    """Run the quiz."""
    welcome_player()

    while True:
        choice = main_menu()

        if choice == 1:
            selected_continent = select_continent()
            questions = generate_questions(selected_continent)
            ask_questions(questions)
            break

        if choice == 2:
            print("\nThanks for playing!\n")
            break


if __name__ == "__main__":  # Runs main() only when executed directly
    main()
