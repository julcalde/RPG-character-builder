# Character Creator

A simple Python program that allows you to create a fantasy-style character with a name and three stats: **Strength (STR)**, **Intelligence (INT)**, and **Charisma (CHA)**.

The program uses a point-buy system where:
- You have exactly **7 points** to distribute.
- Each stat must be an integer between **1** and **4**.
- The sum of all three stats must equal **7**.

The character sheet is displayed using filled (●) and empty (○) dots for a visual representation of each stat (out of a maximum of 10 for display purposes).

## Example Output
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○

## Requirements

- Python 3.6 or higher (no external dependencies)

## How to Run

1. Save the code to a file, e.g., `character_creation.py`
2. Open a terminal/command prompt
3. Run the program:

```bash
python3 character_creator.py
```

4. Follow the on-screen prompts:
"Enter character name (max 10 characters, no spaces)"
"You have 7 points to distribute between Strength (STR), Intelligence (INT), and Charisma (CHA).
Each stat must be an integer between 1 and 4."

The program will validate your input and display error messages if the rules are not followed. Once a valid character is created, it will print the formatted character sheet.

## Rules Enforced

Name must be a non-empty string, ≤ 10 characters, no spaces.

All stats must be integers.

Each stat must be between 1 and 4 inclusive.

Total points (STR + INT + CHA) must equal exactly 7.

## Customization

The code is intentionally simple and easy to modify:

Change the display length (currently 10 dots per stat) by adjusting the multiplier in empty_dot*(10-stat)
Add more stats by extending the create_character function and the input loop
Modify the symbols by changing full_dot and empty_dot at the top of the file

Enjoy creating your characters!