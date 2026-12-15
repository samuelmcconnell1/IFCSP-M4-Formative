# Capital City Quiz 🌍
![Capital City Quiz](Globe_spin.gif)

This repository contains a simple terminal-based geography quiz, where the user is asked to identify the capital city for 5 countries from their chosen continent.
This has been created for the Module4 Formative for LCSCI4278A Intensive Foundations of Computer Science and Programming course.

## Description:
Capital City Quiz is an interactive terminal based python application, created to test a players knowledge of capital cities across the world.
Players can select a continent, and will be given five randomly generated multiple choice questions to answer. Each question provides three incorrect options and one correct option to choose from. A point is awarded for each correct answer.
The design uses a modular structure, splitting out player interaction, quiz functionality, a dictionary containing the geographic data and terminal formatting.

## Features
- **Player Greeting**: Player is greeted and required to input their name.
- **Continent Selection**: Choose the category of questions from six continents: Europe, Asia, Africa, North America, South America and Oceania.
-  **Randomised Questions**: Five countries are randomly selected from the chose continent.
-  **Multiple-choice selection for answers**: Each question presents four possible answers, three incorrect and one correct, in a randomised order.
-  **Score Tracking**: One point is awarded for each correct answer.
-  **Input Validation**: Ensures a valid numerical selection is entered into the terminal.
-  **Coloured Terminal Output**: Uses ANSI codes to highlight headings and questions.
-  **Modular Design**: Different parts of the application are separated into individual Python modules.

## Getting Started

### Prerequisites
- Python 3 installed on your PC.
- Git / GitHub to clone the repository.

### Installation
1. Clone the GitHub repository:
git clone https://github.com/samuelmcconnell1/IFCSP-M4-Formative.git

2. Navigate to the project directory:
cd IFCSP-M4-Formative

3. Run the application:
python main.py

## How to play
1. Launch the application by running main.py
2. Enter your name when prompted.
3. Select **Play Quiz** from the main menu.
4. Select one of the six available continents by entering a number between 1 and 6 in the terminal.
5. Answer five multiple-choice questions by entering a number between 1 and 4 in the terminal.
6. Receive feedback after each answer, as well as a running score.
7. After all five questions are answered, receive a final score.

## Gameplay example
Capital City quiz!

What is your name?
Samuel

Hello, Samuel!

What would you like to do?
1. Play Quiz
2. Exit

Enter your choice (1-2):
1

Select a Continent:
1. Europe
2. Asia
3. Africa
4. North America
5. South America
6. Oceania

Enter the number for the Continent you wish to select:
1

You have selected: Europe

What is the capital of Germany?
1. Athens
2. Madrid
3. Berlin
4. Amsterdam

Enter your answer (1-4):
3

Correct!
+1 point. Score: 1/5.

What is the capital of Italy?
1. Amsterdam
2. Paris
3. Madrid
4. Rome

Enter your answer (1-4):
2

Incorrect! The correct answer was Rome.
