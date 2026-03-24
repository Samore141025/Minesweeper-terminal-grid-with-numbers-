# 💣 Terminal Minesweeper Pro

A feature-rich, terminal-based implementation of the classic Minesweeper game written in Python. Designed for speed, stability, and a premium terminal experience.

![Minesweeper Preview](https://img.shields.io/badge/Game-Minesweeper-blue)
![Python Version](https://img.shields.io/badge/python-3.6+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## ✨ Features

-   **Premium Terminal UI**: Clean grid rendering with multi-digit coordinate support.
-   **First-Click Safety**: Your first move is guaranteed to be safe; mines are generated *after* your first click.
-   **Flood-Fill Reveal**: Intelligent iterative algorithm (BFS) to reveal large empty areas without recursion limits.
-   **Pro Commands**: Fast input handling using flexible command formats.
-   **Flagging System**: Easily mark suspected mines to avoid accidental clicks.
-   **Custom Difficulty**: Play the standard 10x10 or define your own grid size and mine density.

## 🚀 Getting Started

### Prerequisites

-   Python 3.6 or higher.
-   No external dependencies required!

### Installation

Clone the repository and jump right in:

```bash
git clone https://github.com/samore141025/terminal-minesweeper.git
cd terminal-minesweeper
```

### Running the Game

Simply run the script with Python:

```bash
python minesweeper.py
```

## 🎮 How to Play

When the game starts, you can choose the default settings or create a custom board.

### Controls

| Action | Command Format | Example |
| :--- | :--- | :--- |
| **Reveal Cell** | `row,col` or `row col` | `5,2` or `5 2` |
| **Flag Mine** | `flag row col` or `row,col,f` | `flag 5 2` or `5,2,f` |
| **Quit Game** | `exit` or `q` | `exit` |

### Legend

-   `?` : Hidden cell
-   `·` : Revealed empty (0 neighbors)
-   `1-8` : Number of adjacent mines
-   `F` : Flagged cell
-   `*` : Mine (revealed on game over)

## 🛠️ Implementation Details

-   **Language**: Python 3
-   **Logic**: 2D Grid with state-tracking dictionaries.
-   **Search**: Iterative Breadth-First Search (BFS) for recursive reveals.
-   **Safety**: First-click protection by delaying mine generation.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

---
Made with ❤️ for the terminal.
