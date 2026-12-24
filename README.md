# Build an RPG Character

A vanilla Python command-line function built for the **freeCodeCamp Python Certification** curriculum. The program validates character attributes and generates a formatted RPG character stat sheet using visual progress indicators.

In addition to practicing core Python fundamentals, this repository was developed locally and managed end-to-end via the **Git CLI** to practice incremental, atomic version control.

---

## Project Overview

The `create_character(name, strength, intelligence, charisma)` function enforces strict validation rules on character creation before returning a formatted 4-line stat block:

* **Name Validation:**
  * Must be a valid `str` and non-empty
  * Maximum of 10 characters with no spaces
* **Stat Validation:**
  * `strength`, `intelligence`, and `charisma` must all be integers (`int`)
  * Each stat must be between `1` and `4` (inclusive)
  * Total stat points across all three attributes must equal `7`
* **Visual Output:** Renders each stat on a 10-point scale using filled (`●`) and empty (`○`) dots.

### Example Usage & Output

```python
from build_rpg_character import create_character

print(create_character("ren", 4, 2, 1))
```

```text
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
```

---

## What I Practiced

### Python Fundamentals
* **Input & Type Validation:** Using `isinstance()`, string methods, and conditional guard clauses (`if / elif / else`) to handle edge cases cleanly.
* **String Formatting & Multiplication:** Combining f-strings (`\n` multiline formatting) with string multiplication (`full_dot * strength`) to dynamically render stat bars.
* **Zero External Dependencies:** Built strictly with Python's standard built-in types and functions.

### Git & CLI Workflow
* **Repository Initialization & Hygiene:** Configured a clean local repository from the terminal with a `.gitignore` file (`__pycache__/`, `*.py[cod]`, `.DS_Store`) before committing source code.
* **Atomic Commits:** Broke down all 5 user stories into 15+ small, single-purpose commits—testing each validation rule individually with `print()` statements before refactoring to final `return` values.
* **Remote Synchronization:** Connected and pushed the local repository to GitHub directly from the command line.

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jerrelmccoy/build_an_rpg_character.git
   cd build_an_rpg_character
   ```

2. **Run the script (requires Python 3):**
   ```bash
   python3 build_rpg_character.py
   ```
   
---

*Note: This `README.md` was generated with the assistance of AI and reviewed by the author for accuracy.*
