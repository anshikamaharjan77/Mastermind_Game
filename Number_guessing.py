import tkinter as tk
from tkinter import messagebox
import random

class MastermindGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mastermind Game")
        self.root.geometry("500x650")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)

        self.secret_num = random.randrange(1000, 10000)
        self.attempts = 0
        
        self.create_widgets()
        
    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="🎯 MASTERMIND",
            font=('Arial', 30, 'bold'),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        title.pack(pady=20)
        
        subtitle = tk.Label(
            self.root,
            text="Guess the 4-digit number",
            font=('Arial', 12),
            bg='#2c3e50',
            fg='#bdc3c7'
        )
        subtitle.pack(pady=(0, 20))

        info_frame = tk.Frame(self.root, bg='#34495e', padx=10, pady=10)
        info_frame.pack(fill='x', padx=20, pady=10)
        
        self.attempts_label = tk.Label(
            info_frame,
            text=f"Attempts: 0",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='#ecf0f1'
        )
        self.attempts_label.pack(side='left')
        
        self.status_label = tk.Label(
            info_frame,
            text="💡 Enter 4 digits",
            font=('Arial', 11),
            bg='#34495e',
            fg='#bdc3c7'
        )
        self.status_label.pack(side='right')
        
        # History display frame
        history_frame = tk.Frame(self.root, bg='#34495e')
        history_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.history_text = tk.Text(
            history_frame,
            height=12,
            font=('Courier', 14),
            bg='#2c3e50',
            fg='#ecf0f1',
            relief='flat',
            bd=0,
            wrap='none'
        )
        self.history_text.pack(fill='both', expand=True)
        self.history_text.config(state='disabled')
        
        # Input frame
        input_frame = tk.Frame(self.root, bg='#2c3e50')
        input_frame.pack(pady=10)
        
        # Entry
        self.guess_entry = tk.Entry(
            input_frame,
            font=('Arial', 20, 'bold'),
            width=10,
            justify='center',
            bg='#34495e',
            fg='#ecf0f1',
            relief='flat',
            bd=2
        )
        self.guess_entry.pack(pady=5)
        self.guess_entry.focus()
        
        # Buttons 
        button_frame = tk.Frame(self.root, bg='#2c3e50')
        button_frame.pack(pady=10)
        
        # Guess button
        self.guess_btn = tk.Button(
            button_frame,
            text="CHECK GUESS",
            font=('Arial', 12, 'bold'),
            bg='#3498db',
            fg='white',
            padx=30,
            pady=8,
            relief='flat',
            cursor='hand2',
            command=self.check_guess
        )
        self.guess_btn.pack(side='left', padx=5)
        
        # New game button
        new_btn = tk.Button(
            button_frame,
            text="NEW GAME",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=8,
            relief='flat',
            cursor='hand2',
            command=self.new_game
        )
        new_btn.pack(side='left', padx=5)
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.check_guess())
        
        # Initial message
        self.update_history("🎮 Welcome! Try to guess the 4-digit number.\n", '#ecf0f1')
    
    def update_history(self, text, color='#ecf0f1'):
        """Update history display"""
        self.history_text.config(state='normal')
        self.history_text.insert('end', text)
        self.history_text.see('end')
        self.history_text.config(state='disabled')
    
    def check_guess(self):
        """Check guess (same logic as original)"""
        guess_text = self.guess_entry.get().strip()
        
        try:
            guess = int(guess_text)
            if guess < 1000 or guess > 9999:
                messagebox.showwarning("Invalid", "Please enter a 4-digit number!")
                self.guess_entry.delete(0, tk.END)
                return
        except ValueError:
            messagebox.showwarning("Invalid", "Please enter numeric digits only!")
            self.guess_entry.delete(0, tk.END)
            return
        
        self.attempts += 1
        self.attempts_label.config(text=f"Attempts: {self.attempts}")
        
        # Convert to strings 
        guess_str = str(guess)
        secret_str = str(self.secret_num)
        
        # Check win 
        if guess == self.secret_num:
            self.update_history(f"\n✅ {guess_str} - PERFECT! 🎉\n", '#2ecc71')
            self.update_history(f"🎊 You won in {self.attempts} tries!\n", '#f1c40f')
            self.guess_entry.config(state='disabled')
            self.guess_btn.config(state='disabled')
            self.status_label.config(text="🏆 You won!")
            return
        
        # Count correct digits 
        count = 0
        correct = ['X'] * 4
        
        for i in range(4):
            if guess_str[i] == secret_str[i]:
                count += 1
                correct[i] = guess_str[i]
        
        # Display result
        result = f"\n#{self.attempts} {guess_str} → {count} correct"
        if count > 0:
            result += f" [{''.join(correct)}]"
            color = '#f1c40f'  
        else:
            color = '#e74c3c' 
        
        self.update_history(f"{result}\n", color)
        
        # Update status
        if count > 0:
            self.status_label.config(text=f"✅ {count} digit(s) correct!")
        else:
            self.status_label.config(text="❌ No digits correct!")
        
        # Clear entry
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()
    
    def new_game(self):
        """Reset game (same as original)"""
        self.secret_num = random.randrange(1000, 10000)
        self.attempts = 0
        
        # Clear history
        self.history_text.config(state='normal')
        self.history_text.delete(1.0, tk.END)
        self.history_text.config(state='disabled')
        
        # Reset UI
        self.attempts_label.config(text="Attempts: 0")
        self.status_label.config(text="💡 Enter 4 digits")
        self.guess_entry.config(state='normal')
        self.guess_btn.config(state='normal')
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()
        
        self.update_history("🔄 New game started!\n", '#3498db')
        self.update_history("🎮 Try to guess the 4-digit number.\n", '#ecf0f1')

def main():
    root = tk.Tk()
    game = MastermindGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()