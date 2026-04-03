# N-Queens Problem 👑

A Python solution to the classic N-Queens problem using a backtracking algorithm. Places N queens on an N×N chessboard such that no two queens threaten each other.

Built as part of my **Codveda Technology** Python Development Internship — Level 3, Task 3.

---

## 🚀 Features

- Solves the N-Queens problem for any value of N
- Uses recursive backtracking algorithm
- Checks column, upper-left diagonal, and upper-right diagonal safety
- Displays the solution as a visual chessboard
- Handles cases where no solution exists (e.g. N=2, N=3)

---

## 📸 Demo

```
Enter the number of queens: 4

✅ Solution found for 4-Queens:

. Q . .
. . . Q
Q . . .
. . Q .
```

```
Enter the number of queens: 8

✅ Solution found for 8-Queens:

Q . . . . . . .
. . . . Q . . .
. . . . . . . Q
. . . . . Q . .
. . Q . . . . .
. . . . . . Q .
. Q . . . . . .
. . . Q . . . .
```

```
Enter the number of queens: 3
❌ No solution found.
```

---

## 🛠 Tech Stack

- Python 3.x
- No external libraries required

---

## ⚙️ How to Run

1. Clone the repository:
```bash
git clone https://github.com/benedictkendima/n-queens-python.git
```

2. Navigate into the project folder:
```bash
cd n-queens-python
```

3. Run the script:
```bash
python main.py
```

4. Enter the number of queens when prompted:
```
Enter the number of queens: 8
```

---

## 🧠 How It Works

### The Board
The chessboard is represented as a 2D list of zeros and ones:
- `0` = empty cell
- `1` = queen placed

### Safety Check (`is_safe`)
Before placing a queen at `(row, col)`, three directions are checked:
- **Column** — no queen in the same column above
- **Upper-left diagonal** — no queen on the diagonal going up-left
- **Upper-right diagonal** — no queen on the diagonal going up-right

### Backtracking (`solve`)
Queens are placed row by row:
1. Try each column in the current row
2. If the position is safe → place the queen
3. Recursively try to place a queen in the next row
4. If placing fails → **remove the queen and try the next column**
5. If all rows are filled → solution found!

```
Row 0: try col 0 → safe → place queen
Row 1: try col 0 → unsafe
        try col 1 → unsafe
        try col 2 → safe → place queen
Row 2: try all columns → all unsafe → BACKTRACK
Row 1: try col 3 → safe → place queen
...and so on until solution is found
```

---

## 📁 Project Structure

```
n-queens-python/
├── main.py       # N-Queens solver
└── README.md
```

---

## 🧠 Concepts Covered

- Backtracking algorithm
- Recursive problem solving
- 2D list (matrix) representation
- Safety constraint checking
- Diagonal traversal with index manipulation
- List comprehension for board creation
- `if __name__ == "__main__"` best practice

---

## 👨‍💻 Author

**Benedict Kendima**
- GitHub: [@benedictkendima](https://github.com/benedictkendima)
- LinkedIn: [benedict-kendima-882b09300](https://linkedin.com/in/benedict-kendima-882b09300)

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).