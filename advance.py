import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip
import json
import os
from datetime import datetime

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("600x500")
        
        # Password history
        self.history_file = "password_history.json"
        self.password_history = self.load_history()
        
        # GUI setup
        self.create_widgets()
        
    def create_widgets(self):
        """Create all GUI components"""
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill="both", expand=True)
        
        # Password settings
        settings_frame = ttk.LabelFrame(main_frame, text="Password Settings")
        settings_frame.pack(fill="x", pady=5)
        
        # Length control
        ttk.Label(settings_frame, text="Length:").grid(row=0, column=0, sticky="e")
        self.length_var = tk.IntVar(value=16)
        self.length_slider = ttk.Scale(settings_frame, from_=8, to=64, variable=self.length_var, 
                                      command=lambda v: self.length_display.config(text=str(int(float(v)))))
        self.length_slider.grid(row=0, column=1, sticky="ew")
        self.length_display = ttk.Label(settings_frame, text="16")
        self.length_display.grid(row=0, column=2, padx=5)
        
        # Character types
        self.letters_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, text="Letters (A-Z, a-z)", variable=self.letters_var).grid(row=1, column=0, columnspan=3, sticky="w")
        
        self.numbers_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, text="Numbers (0-9)", variable=self.numbers_var).grid(row=2, column=0, columnspan=3, sticky="w")
        
        self.symbols_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, text="Symbols (!@#$%^&*)", variable=self.symbols_var).grid(row=3, column=0, columnspan=3, sticky="w")
        
        # Custom exclusions
        ttk.Label(settings_frame, text="Exclude characters:").grid(row=4, column=0, sticky="e")
        self.exclude_var = tk.StringVar()
        ttk.Entry(settings_frame, textvariable=self.exclude_var, width=20).grid(row=4, column=1, sticky="w")
        
        # Generate button
        generate_btn = ttk.Button(main_frame, text="Generate Password", command=self.generate_password)
        generate_btn.pack(pady=10)
        
        # Password display
        self.password_frame = ttk.LabelFrame(main_frame, text="Generated Password")
        self.password_frame.pack(fill="x", pady=5)
        
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(self.password_frame, textvariable=self.password_var, 
                                      font=('Courier', 12), state='readonly')
        self.password_entry.pack(fill="x", padx=5, pady=5)
        
        # Strength meter
        self.strength_var = tk.StringVar(value="Strength: ")
        self.strength_label = ttk.Label(self.password_frame, textvariable=self.strength_var)
        self.strength_label.pack()
        
        # Action buttons
        btn_frame = ttk.Frame(self.password_frame)
        btn_frame.pack(pady=5)
        
        copy_btn = ttk.Button(btn_frame, text="Copy to Clipboard", command=self.copy_to_clipboard)
        copy_btn.pack(side="left", padx=5)
        
        save_btn = ttk.Button(btn_frame, text="Save to History", command=self.save_to_history)
        save_btn.pack(side="left", padx=5)
        
        # Password history
        history_frame = ttk.LabelFrame(main_frame, text="Password History")
        history_frame.pack(fill="both", expand=True, pady=5)
        
        self.history_tree = ttk.Treeview(history_frame, columns=('date', 'password'), show='headings')
        self.history_tree.heading('date', text='Date Generated')
        self.history_tree.heading('password', text='Password')
        self.history_tree.column('date', width=150)
        self.history_tree.column('password', width=300)
        self.history_tree.pack(fill="both", expand=True)
        
        # Load history
        self.update_history_display()
        
    def generate_password(self):
        """Generate password based on current settings"""
        length = self.length_var.get()
        use_letters = self.letters_var.get()
        use_numbers = self.numbers_var.get()
        use_symbols = self.symbols_var.get()
        exclude_chars = self.exclude_var.get()
        
        characters = ""
        if use_letters:
            characters += string.ascii_letters
        if use_numbers:
            characters += string.digits
        if use_symbols:
            characters += string.punctuation
        
        if not characters:
            messagebox.showerror("Error", "At least one character type must be selected")
            return
        
        # Remove excluded characters
        if exclude_chars:
            characters = ''.join(c for c in characters if c not in exclude_chars)
            if not characters:
                messagebox.showerror("Error", "No characters left after exclusions")
                return
        
        password = ''.join(random.choice(characters) for _ in range(length))
        self.password_var.set(password)
        self.assess_password_strength(password)
        
    def assess_password_strength(self, password):
        """Evaluate and display password strength"""
        length = len(password)
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in string.punctuation for c in password)
        
        score = 0
        if length >= 12: score += 2
        elif length >= 8: score += 1
        
        if has_upper and has_lower: score += 1
        if has_digit: score += 1
        if has_symbol: score += 1
        
        if score >= 5:
            strength = "Very Strong"
            color = "green"
        elif score >= 4:
            strength = "Strong"
            color = "dark green"
        elif score >= 3:
            strength = "Good"
            color = "blue"
        elif score >= 2:
            strength = "Weak"
            color = "orange"
        else:
            strength = "Very Weak"
            color = "red"
        
        self.strength_var.set(f"Strength: {strength}")
        self.strength_label.config(foreground=color)
        
    def copy_to_clipboard(self):
        """Copy password to clipboard"""
        password = self.password_var.get()
        if password:
            pyperclip.copy(password)
            messagebox.showinfo("Success", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No password generated yet")
            
    def save_to_history(self):
        """Save current password to history"""
        password = self.password_var.get()
        if not password:
            messagebox.showwarning("Warning", "No password generated yet")
            return
            
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.password_history.append({"date": timestamp, "password": password})
        self.save_history()
        self.update_history_display()
        messagebox.showinfo("Success", "Password saved to history")
        
    def update_history_display(self):
        """Update the history treeview"""
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
            
        for entry in sorted(self.password_history, 
                          key=lambda x: x['date'], reverse=True)[:20]:  # Show last 20
            self.history_tree.insert('', 'end', values=(entry['date'], entry['password']))
            
    def load_history(self):
        """Load password history from file"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []
        
    def save_history(self):
        """Save password history to file"""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.password_history, f, indent=2)
        except IOError:
            messagebox.showerror("Error", "Failed to save history")
            
    def on_closing(self):
        """Handle window closing"""
        self.save_history()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()