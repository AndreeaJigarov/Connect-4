The game is described [here](https://en.wikipedia.org/wiki/Connect_Four)

# 🔵🔴 Connect Four AI (Python)

A fully functional implementation of Connect Four featuring a layered architecture and a strategic computer opponent. The project focuses on algorithmic efficiency, clean software design, and rigorous data validation.

---

### 🧠 Strategic AI Implementation

* **Minimax Algorithm** 🤖: The computer player evaluates the game tree to a specified depth to predict optimal moves.
* **Alpha-Beta Pruning** ✂️: Optimized search process that prunes branches of the decision tree that do not need exploration, significantly increasing computation speed.
* **Heuristic Evaluation** 📈: A custom scoring engine analyzes the board for "windows" of four cells, assigning weights to center-column control and potential 2, 3, or 4-in-a-row sequences for both the AI and the opponent.



---

### 🏗️ Software Architecture

The system follows a **Layered Architecture** pattern to ensure decoupling and maintainability:

1.  **Domain Layer** (`domain.py`): Defines the `Board` and core data structures. It includes a custom `copy()` method for board simulation to prevent reference side effects during AI calculations.
2.  **Game Logic Layer** (`game.py`): Manages the core rules, including gravity simulation (finding the next open row), win detection across four axes (horizontal, vertical, and two diagonals), and draw conditions.
3.  **UI Layer** (`ui.py`): A robust console interface that handles user input, translates column letters (A-G) to indices, and manages the main game loop.

---

### 📂 Feature Overview

* **Competitive Play**: Human vs. Computer mode with a strategic AI opponent.
* **Input Validation**: Custom error handling (`InvalidColumnError`, `FullColumnError`) protects the system against invalid user moves and non-integer inputs.
* **Automated Testing**: Non-trivial methods (win detection, gravity logic, and move validation) are covered by **PyUnit (unittest)** test cases to ensure reliability.

---

### 🚀 How to Run

1. **Prerequisites**: Ensure you have Python 3.x installed.
2. **Execute**: Run the main entry point:
   ```bash
   python ui.py






