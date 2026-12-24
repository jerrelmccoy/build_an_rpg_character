"""

**************************
* Build an RPG Character *
**************************

In this lab you will practice the basics of Python by building a small app that creates a character for an RPG adventure.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

1.  You should have a function named create_character.
2.  The function should accept, in order, a character name followed by three stats: strength, intelligence, and charisma.
3.  The character name should be validated:
    - If the character name is not a string, the function should return The character name should be a string.
    - If the character name is an empty string, the function should return The character should have a name.
    - If the character name is longer than 10 characters, the function should return The character name is too long.
    - If the character name contains spaces, the function should return The character name should not contain spaces.
4.  The stats should also be validated:
    - If one or more stats are not integers, the function should return All stats should be integers.
    - If one or more stats are less than 1, the function should return All stats should be no less than 1.
    - If one or more stats are more than 4, the function should return All stats should be no more than 4.
    - If the sum of all stats does not equal 7, the function should return The character should start with 7 points.
5.  If all values pass the verification, the function should return a string with four lines:
    - The first line should contain the character name.
    - Lines 2-4 should start with the stat abbreviation, STR, INT, or CHA (in this order), then a space, and then a number of full dots (●) equal to the value of the stat, and a number of empty dots (○) to reach 10. Example: if the value of strength is 3, there must be 3 full dots followed by 7 empty dots. The dots are given in the editor.

    Here's the string that should be returned by create_character('ren', 4, 2, 1):

Example Code
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
Note: While str and int are common abbreviations for the stats, Python also uses those names for its string and integer types, so it's best if you avoid using them as variable names.

"""

full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):

    if not isinstance(name, str):
        return "The character name should be a string."
    elif name == "":
        return "The character should have a name."
    elif len(name) > 10:
        return "The character name is too long"
    elif " " in name:
        return "The character name should not contain spaces."
    elif not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return "All stats should be integers"
    elif strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
    elif strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"
    elif strength + intelligence + charisma != 7:
        return "The character should start with 7 points."
    else:
        return f"{name}\nSTR {full_dot * strength}{empty_dot * (10 - strength)}\nINT {full_dot * intelligence}{empty_dot * (10 - intelligence)}\nCHA {full_dot * charisma}{empty_dot * (10 - charisma)}"

create_character("Earl", 1, 3, 3)
