"""Functions to ask the player name and navigate to the quiz."""

import time

from text_colour import TextColours


def welcome_player() -> str:
    """Greet the user and asks their name."""
    print(
        f"\n{TextColours.PINK}Capital City quiz!{TextColours.RESET_COLOUR}",
    )
    player_name = input(
        f"\n{TextColours.CYAN}What is your name?{TextColours.RESET_COLOUR}\n\n",
    ).strip()
    print(f"\nHello, {player_name}!")
    time.sleep(1)
    return player_name


def main_menu() -> int:
    """Display the user's options in a menu."""
    while True:
        print(
            f"\n{TextColours.PINK}"
            "What would you like to do?"
            f"{TextColours.RESET_COLOUR}\n",
        )
        print("1. Play Quiz")
        print("2. Exit\n")
        menu_choice = input("Enter your choice (1-2):\n\n")
        if menu_choice.isdigit() and 1 <= int(menu_choice) <= 2:
            return int(menu_choice)
        else:
            print(
                f"\n{TextColours.YELLOW}"
                "'{menu_choice}' is not a valid option."
                "{TextColours.RESET_COLOUR}",
            )
