"""Functions which selects the quiz topic and questions.

Calls the relevant functions required to choose a Continent.
Questions are generated using the Continent, Country and Capital
from the countries_dictionary.py file.
"""

import random
import time

from countries_dictionary import countries_capitals
from text_colour import TextColours


def select_continent() -> str:
    """Provide the user with a numbered list of continents to select from.

    Validates the users input to ensure it is a number,
    and the value is within the total count of available in the dictionary.
    Returns the name of the selected continent in the terminal.
    """
    print(f"\n{TextColours.PINK}Select a Continent:{TextColours.RESET_COLOUR}\n")

    continents = list(countries_capitals.keys())
    for number, continent in enumerate(continents, 1):
        print(f"{number}. {continent}")

    while True:
        continent_choice = input(
            f"\n{TextColours.CYAN}"
            "Enter the number for the Continent you wish to select:"
            f"{TextColours.RESET_COLOUR}\n\n",
        )

        if continent_choice.isdigit() and 1 <= int(continent_choice) <= len(continents):
            selected_continent = continents[int(continent_choice) - 1]
            print(
                "\nYou have selected: "
                f"{TextColours.GREEN}{selected_continent}{TextColours.RESET_COLOUR}",
            )
            time.sleep(2)
            return selected_continent

        else:
            print(
                f"\n{TextColours.YELLOW}"
                "Please enter a valid number"
                f"{TextColours.RESET_COLOUR}",
            )


def generate_questions(selected_continent: str) -> list:
    """Ask 5 random multiple-choice questions from the selected continent.

    Awards 1 point for each correct answer and returns the final score.
    """
    continent_countries = countries_capitals[selected_continent]
    selected_countries = random.sample(list(continent_countries.keys()), 5)

    questions = []

    for country in selected_countries:
        correct_answer = continent_countries[country]
        wrong_answers = random.sample(
            [
                capital
                for capital in continent_countries.values()
                if capital != correct_answer
            ],
            3,
        )
        options = [*wrong_answers, correct_answer]
        random.shuffle(options)
        questions.append((country, correct_answer, options))
    return questions


def ask_questions(questions: list) -> int:
    """Asks each question using the countries selected in the generate_questions function.

    Awards 1 point to the score for each correct answer.
    """
    score = 0

    for country, correct_answer, options in questions:
        print(
            f"\n{TextColours.PINK}"
            f"What is the capital of {country}?"
            f"{TextColours.RESET_COLOUR}\n",
        )

        for number, capital in enumerate(options, 1):
            print(f"{number}. {capital}")

        while True:
            answer = input(
                f"\n{TextColours.CYAN}"
                "Enter your answer (1-4):"
                f"{TextColours.RESET_COLOUR}\n\n",
            )
            if answer.isdigit() and 1 <= int(answer) <= 4:
                break
            else:
                print(
                    f"{TextColours.YELLOW}"
                    "\nPlease enter a valid number."
                    f"{TextColours.RESET_COLOUR}",
                )

        selected_answer = options[int(answer) - 1]

        if selected_answer == correct_answer:
            print(f"\n{TextColours.GREEN}Correct!{TextColours.RESET_COLOUR}")
            score += 1
            print(
                f"\n{TextColours.GREEN}"
                f"+1 point. {TextColours.RESET_COLOUR}"
                f"Score: {score}/5.\n",
            )
            time.sleep(1)

        else:
            print(
                f"\n{TextColours.RED}Incorrect! {TextColours.RESET_COLOUR}"
                f"The correct answer was {correct_answer}.",
            )
            time.sleep(1)

    print(f"\n{TextColours.PINK}Quiz complete!{TextColours.RESET_COLOUR}")
    print(
        f"Your final score is {TextColours.GREEN}"
        f"{score}/5.{TextColours.RESET_COLOUR}\n",
    )
    return score
