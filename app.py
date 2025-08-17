import tkinter as tk
from tkinter import messagebox
import string
import random
import pyperclip

def generate_password():
    try:
        length = int(length_entry.get())
        if length < 1:
            raise ValueError("Length must be at least 1.")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid password length.")
        return

    characters = ""
    if var_letters.get():
        characters += string.ascii_letters
    if var_digits.get():
        characters += string.digits
    if var_symbols.get():
        characters += string.punctuation

    if not characters:
        messagebox.showerror("Error", "Select at least one character type.")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_var.set(password)

def copy_to_clipboard():
    pyperclip.copy(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI setup
root = tk.Tk()
root.title("Secure Password Generator 🔐")
root.geometry("600x600")

# Fonts and spacing
label_font = ("Arial", 14)
entry_font = ("Arial", 13)

# Layout
tk.Label(root, text="Password Length:", font=label_font).pack(pady=15)
length_entry = tk.Entry(root, font=entry_font, justify="center")
length_entry.pack()

var_letters = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Letters (A-Z a-z)", variable=var_letters, font=entry_font).pack(pady=10)
tk.Checkbutton(root, text="Include Digits (0-9)", variable=var_digits, font=entry_font).pack(pady=10)
tk.Checkbutton(root, text="Include Symbols (!@#...) ", variable=var_symbols, font=entry_font).pack(pady=10)

tk.Button(root, text="Generate Password ✨", command=generate_password, font=("Arial", 14), bg="#4CAF50", fg="white").pack(pady=20)

password_var = tk.StringVar()
tk.Entry(root, textvariable=password_var, width=35, font=("Arial", 14), justify="center", state="readonly").pack(pady=15)

tk.Button(root, text="Copy to Clipboard 📋", command=copy_to_clipboard, font=("Arial", 14), bg="#2196F3", fg="white").pack(pady=10)

# Exit button (optional)
tk.Button(root, text="Exit", command=root.destroy, font=("Arial", 12), bg="gray", fg="white").pack(pady=20)

root.mainloop()
