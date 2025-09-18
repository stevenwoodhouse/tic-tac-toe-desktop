import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe - Player vs Computer")
        self.root.geometry("450x600")
        self.root.resizable(False, False)
        
        # Game state
        self.board = [''] * 9
        self.current_player = 'X'  # Player is X, Computer is O
        self.game_over = False
        
        # Create the game board
        self.create_widgets()
        
        # Start the game
        self.root.mainloop()
    
    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="Tic Tac Toe", font=("Arial", 24, "bold"))
        title_label.pack(pady=20)
        
        # Current player indicator
        self.status_label = tk.Label(self.root, text="Your turn (X)", font=("Arial", 14))
        self.status_label.pack(pady=10)
        
        # Game board frame
        board_frame = tk.Frame(self.root)
        board_frame.pack(pady=20)
        
        # Create 3x3 grid of buttons
        self.buttons = []
        for i in range(3):
            row = []
            for j in range(3):
                button = tk.Button(
                    board_frame,
                    text="",
                    font=("Arial", 24, "bold"),
                    width=4,
                    height=2,
                    command=lambda row=i, col=j: self.on_button_click(row, col)
                )
                button.grid(row=i, column=j, padx=5, pady=5)
                row.append(button)
            self.buttons.append(row)
        
        # Reset button
        reset_button = tk.Button(
            self.root,
            text="🔄 New Game",
            font=("Arial", 14, "bold"),
            command=self.reset_game,
            bg="#4CAF50",
            fg="white",
            padx=30,
            pady=15,
            relief="raised",
            bd=3
        )
        reset_button.pack(side=tk.BOTTOM, pady=30, fill=tk.X, padx=50)
    
    def on_button_click(self, row, col):
        """Handle player move"""
        if self.game_over or self.board[row * 3 + col] != '':
            return
        
        # Player move
        self.make_move(row, col, 'X')
        
        if self.check_winner():
            self.status_label.config(text="You Win! 🎉")
            self.game_over = True
            messagebox.showinfo("Game Over", "Congratulations! You won!")
            return
        
        if self.is_board_full():
            self.status_label.config(text="It's a Draw!")
            self.game_over = True
            messagebox.showinfo("Game Over", "It's a draw!")
            return
        
        # Computer's turn
        self.status_label.config(text="Computer's turn (O)")
        self.root.after(500, self.computer_move)  # Small delay for better UX
    
    def computer_move(self):
        """Handle computer move using simple AI"""
        if self.game_over:
            return
        
        # Try to win first
        move = self.find_winning_move('O')
        if move is None:
            # Try to block player from winning
            move = self.find_winning_move('X')
        
        if move is None:
            # Take center if available
            if self.board[4] == '':
                move = (1, 1)
            else:
                # Take a corner
                corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
                available_corners = [pos for pos in corners if self.board[pos[0] * 3 + pos[1]] == '']
                if available_corners:
                    move = random.choice(available_corners)
                else:
                    # Take any available spot
                    available_spots = [(i, j) for i in range(3) for j in range(3) if self.board[i * 3 + j] == '']
                    if available_spots:
                        move = random.choice(available_spots)
        
        if move:
            row, col = move
            self.make_move(row, col, 'O')
            
            if self.check_winner():
                self.status_label.config(text="Computer Wins! 🤖")
                self.game_over = True
                messagebox.showinfo("Game Over", "Computer won! Better luck next time!")
                return
            
            if self.is_board_full():
                self.status_label.config(text="It's a Draw!")
                self.game_over = True
                messagebox.showinfo("Game Over", "It's a draw!")
                return
            
            self.status_label.config(text="Your turn (X)")
    
    def make_move(self, row, col, player):
        """Make a move on the board"""
        self.board[row * 3 + col] = player
        self.buttons[row][col].config(text=player)
        if player == 'X':
            self.buttons[row][col].config(fg='blue')
        else:
            self.buttons[row][col].config(fg='red')
    
    def find_winning_move(self, player):
        """Find a winning move for the given player"""
        for i in range(3):
            for j in range(3):
                if self.board[i * 3 + j] == '':
                    # Try this move
                    self.board[i * 3 + j] = player
                    if self.check_winner():
                        self.board[i * 3 + j] = ''  # Undo the move
                        return (i, j)
                    self.board[i * 3 + j] = ''  # Undo the move
        return None
    
    def check_winner(self):
        """Check if there's a winner"""
        # Check rows
        for i in range(3):
            if (self.board[i * 3] == self.board[i * 3 + 1] == self.board[i * 3 + 2] != ''):
                return True
        
        # Check columns
        for j in range(3):
            if (self.board[j] == self.board[3 + j] == self.board[6 + j] != ''):
                return True
        
        # Check diagonals
        if (self.board[0] == self.board[4] == self.board[8] != ''):
            return True
        if (self.board[2] == self.board[4] == self.board[6] != ''):
            return True
        
        return False
    
    def is_board_full(self):
        """Check if the board is full"""
        return all(cell != '' for cell in self.board)
    
    def reset_game(self):
        """Reset the game to initial state"""
        self.board = [''] * 9
        self.game_over = False
        self.current_player = 'X'
        
        # Reset all buttons
        for row in self.buttons:
            for button in row:
                button.config(text="", fg='black')
        
        self.status_label.config(text="Your turn (X)")

if __name__ == "__main__":
    game = TicTacToe()
