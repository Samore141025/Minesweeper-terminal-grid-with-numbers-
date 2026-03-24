import random
import re
from collections import deque

"""
Terminal Minesweeper Pro (GitHub Ready)
=====================================

A robust, terminal-based Minesweeper implementation.

Features:
- First-click safety (never hit a mine on your first move).
- BFS-based iterative reveal (no recursion depth issues).
- Support for large boards with multi-digit headers.
- Flexible input parsing (r c, r,c, flag r c, r,c,f).

Logic:
1. Grid is initialized as a 2D list of dictionaries.
2. On first click, mines are placed randomly, excluding the clicked cell and neighbors.
3. Adjacent mine counts are pre-calculated after placement.
4. BFS expands from any revealed '0' cell.

Author: samore141025
License: MIT
"""

class Minesweeper:
    def __init__(self, rows=10, cols=10, mine_count=10):
        self.rows = rows
        self.cols = cols
        self.mine_count = mine_count
        self.board = []
        self.game_over = False
        self.won = False
        self.first_click = True
        self.revealed_count = 0
        self.initialize_board()

    def initialize_board(self):
        # Create empty board with metadata
        self.board = [[{'is_mine': False, 'adj_count': 0, 'state': 'hidden'}
                       for _ in range(self.cols)] for _ in range(self.rows)]

    def _get_neighbors(self, r, c):
        neighbors = []
        for dr in range(-1, 2):
            for dc in range(-1, 2):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    neighbors.append((nr, nc))
        return neighbors

    def _place_mines(self, safe_r, safe_c):
        """Places mines randomly, avoiding the first clicked zone (cell + 8 neighbors)."""
        safe_zone = set([(safe_r, safe_c)] + self._get_neighbors(safe_r, safe_c))

        # Calculate all possible non-safe coordinates
        all_coords = [(r, c) for r in range(self.rows) for c in range(self.cols)
                      if (r, c) not in safe_zone]

        # Adjust mine count if user over-provisioned
        max_possible = len(all_coords)
        if self.mine_count > max_possible:
            print(f"\n[Note] Adjusted mines to {max_possible} for safety.")
            self.mine_count = max_possible

        # Pick random spots
        mine_spots = random.sample(all_coords, self.mine_count)
        for r, c in mine_spots:
            self.board[r][c]['is_mine'] = True

        self._compute_numbers()

    def _compute_numbers(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c]['is_mine']:
                    continue
                # Count adjacent mines using sum() 
                self.board[r][c]['adj_count'] = sum(
                    1 for nr, nc in self._get_neighbors(r, c)
                    if self.board[nr][nc]['is_mine']
                )

    def reveal(self, start_r, start_c):
        if self.game_over or self.won:
            return

        # Initialize mines after first click
        if self.first_click:
            self._place_mines(start_r, start_c)
            self.first_click = False

        if self.board[start_r][start_c]['state'] != 'hidden':
            return

        # Check for mine
        if self.board[start_r][start_c]['is_mine']:
            self.board[start_r][start_c]['state'] = 'revealed'
            self.game_over = True
            return

        # Iterative BFS reveal
        queue = deque([(start_r, start_c)])
        self.board[start_r][start_c]['state'] = 'revealed'
        self.revealed_count += 1

        while queue:
            r, c = queue.popleft()
            cell = self.board[r][c]

            # If 0 adjacent, expand to neighbors
            if cell['adj_count'] == 0:
                for nr, nc in self._get_neighbors(r, c):
                    target = self.board[nr][nc]
                    # Reveal neighbors that are hidden or flagged (since 0 neighbor = safe)
                    if target['state'] in ['hidden', 'flagged']:
                        target['state'] = 'revealed'
                        self.revealed_count += 1
                        queue.append((nr, nc))

        # Check for win condition
        if self.revealed_count == (self.rows * self.cols) - self.mine_count:
            self.won = True

    def toggle_flag(self, r, c):
        if self.game_over or self.won or self.board[r][c]['state'] == 'revealed':
            return

        cell = self.board[r][c]
        cell['state'] = 'flagged' if cell['state'] == 'hidden' else 'hidden'

    def get_info(self):
        flags = sum(1 for row in self.board for cell in row if cell['state'] == 'flagged')
        return f"Flags: {flags}/{self.mine_count}"

    def print_board(self, show_mines=False):
        col_indices = list(range(self.cols))
        pad = "     " # 5 spaces for r:3 padding

        # Header: Tens
        if self.cols > 10:
            tens_line = pad + " ".join([str(i // 10) if i >= 10 else " " for i in col_indices])
            print(tens_line)

        # Header: Ones
        ones_line = pad + " ".join([str(i % 10) for i in col_indices])
        print(ones_line)
        print(pad + "--" * self.cols)

        for r in range(self.rows):
            row_str = f"{r:3} |"
            for c in range(self.cols):
                cell = self.board[r][c]
                char = "?"

                if cell['state'] == 'revealed':
                    if cell['is_mine']:
                        char = "*"
                    else:
                        char = str(cell['adj_count']) if cell['adj_count'] > 0 else "·"
                elif cell['state'] == 'flagged':
                    char = "F"
                elif show_mines and cell['is_mine']:
                    char = "*" # Show all mines at end

                row_str += " " + char
            print(row_str)

def main():
    print("\n" + "="*35)
    print("  ⭐ TERMINAL MINESWEEPER PRO ⭐")
    print("="*35)

    # Defaults or Custom
    try:
        choice = input("\nUse default settings (10x10, 10 mines)? (y/n): ").lower()
        if choice == 'n':
            rows = int(input("Rows: "))
            cols = int(input("Cols: "))
            mines = int(input("Mines: "))
            if mines >= rows * cols:
                print("Too many mines. Using max safe limit.")
        else:
            rows, cols, mines = 10, 10, 10
    except ValueError:
        print("Invalid input, using defaults.")
        rows, cols, mines = 10, 10, 10

    game = Minesweeper(rows, cols, mines)

    # Patterns: r,c | r c | flag r c | r,c,f
    reveal_pattern = re.compile(r'^(\d+)[,\s]+(\d+)$')
    flag_pattern = re.compile(r'^flag\s+(\d+)\s+(\d+)|^(\d+)[,\s]+(\d+)[,\s]+f$', re.IGNORECASE)

    while not game.game_over and not game.won:
        game.print_board()
        print(f"\n{game.get_info()}")
        print("Reveal: 'r c' | Flag: 'r c f' | Quit: 'q'")

        user_input = input("\nCommand: ").strip().lower()

        if user_input in ['q', 'quit', 'exit']:
            break

        # Flagging check
        f_match = flag_pattern.match(user_input)
        if f_match:
            try:
                r, c = (int(f_match.group(1)), int(f_match.group(2))) if f_match.group(1) else (int(f_match.group(3)), int(f_match.group(4)))
                if 0 <= r < game.rows and 0 <= c < game.cols:
                    game.toggle_flag(r, c)
                else: print("Out of bounds!")
            except: print("Invalid command.")
            continue

        # Reveal check
        r_match = reveal_pattern.match(user_input)
        if r_match:
            try:
                r, c = int(r_match.group(1)), int(r_match.group(2))
                if 0 <= r < game.rows and 0 <= c < game.cols:
                    game.reveal(r, c)
                else: print("Out of bounds!")
            except: print("Invalid command.")
            continue

        if user_input:
            print("Unknown command format.")

    # End State
    game.print_board(show_mines=True)
    if game.won:
        print("\n🏆 YOU WON! Every mine avoided. Legend!")
    elif game.game_over:
        print("\n💥 BOOM! Game Over. Better luck next time.")
    else:
        print("\nGame exited.")

if __name__ == "__main__":
    main()
