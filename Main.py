import tkinter as tk
from tkinter import messagebox
import pyperclip

def table_to_str(table_text):
    rows = table_text.strip().split('\n')
    if not rows:
        return None
    split_rows = [row.split('\t') for row in rows]
    # Validate that all rows have data
    if not all(any(cell.strip() for cell in row) for row in split_rows):
        return None
    joined_rows = ['&'.join(cols) for cols in split_rows]
    result = '@'.join(joined_rows)
    return f'[■({result})]'


def convert_and_copy():
    table_text = input_text.get("1.0", tk.END)
    if not table_text.strip():
        messagebox.showwarning("Warning", "Please paste your table first!")
        return
    
    matrix = table_to_str(table_text)
    if matrix is None:
        messagebox.showerror("Error", "Invalid table format!")
        return
    
    pyperclip.copy(matrix)
    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", matrix)
    messagebox.showinfo("Success", "Converted and copied to clipboard!")


def paste_from_clipboard():
    try:
        clipboard_content = pyperclip.paste()
        if not clipboard_content.strip():
            messagebox.showwarning("Warning", "Clipboard is empty!")
            return
        input_text.delete("1.0", tk.END)
        input_text.insert("1.0", clipboard_content)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to paste from clipboard: {str(e)}")


def clear_all():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


def show_about():
    about_window = tk.Toplevel(root)
    about_window.title("About")
    about_window.geometry("400x400")
    
    # Apply dark mode if active
    if dark_mode:
        about_window.config(bg="#2b2b2b")
        text_bg = "#1e1e1e"
        text_fg = "white"
    else:
        about_window.config(bg="white")
        text_bg = "white"
        text_fg = "black"
    
    # Title
    title_label = tk.Label(about_window, text="Table to MS Word Matrix Converter", 
                          font=("Arial", 12, "bold"), bg=about_window.cget("bg"), fg=text_fg)
    title_label.pack(pady=(20, 10))
    
    # Version
    version_label = tk.Label(about_window, text="Version 1.0.0", 
                            font=("Arial", 10), bg=about_window.cget("bg"), fg=text_fg)
    version_label.pack(pady=5)
    
    # Description
    desc_frame = tk.Frame(about_window, bg=about_window.cget("bg"))
    desc_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
    
    description = """This application converts Excel tables into a 
special matrix format for Microsoft Word.

Simply paste your table from Excel, click 
'Convert & Copy', and paste the result 
into Word.

Developed by: Will Dunlop
GitHub: https://github.com/WilliamDunlop
License: MIT

© 2025 All Rights Reserved"""
    
    desc_text = tk.Text(desc_frame, height=10, width=45, wrap=tk.WORD,
                       bg=text_bg, fg=text_fg, font=("Arial", 9),
                       relief=tk.FLAT, padx=10, pady=10)
    desc_text.insert("1.0", description)
    desc_text.config(state=tk.DISABLED)  # Make it read-only
    desc_text.pack(fill=tk.BOTH, expand=True)
    
    # Close button
    close_button = tk.Button(about_window, text="Close", command=about_window.destroy,
                            bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                            padx=20, pady=5)
    close_button.pack(pady=10)


dark_mode = True  # Start in dark mode

def toggle_dark_mode():
    global dark_mode
    dark_mode = not dark_mode
    
    if dark_mode:
        root.config(bg="#2b2b2b")
        input_text.config(bg="#1e1e1e", fg="white", insertbackground="white")
        output_text.config(bg="#1e1e1e", fg="white", insertbackground="white")
        input_label.config(bg="#2b2b2b", fg="white")
        output_label.config(bg="#2b2b2b", fg="white")
        instructions.config(bg="#2b2b2b", fg="#888888")
        button_frame.config(bg="#2b2b2b")
        dark_mode_button.config(text="☀️ Light Mode")
    else:
        root.config(bg="SystemButtonFace")
        input_text.config(bg="white", fg="black", insertbackground="black")
        output_text.config(bg="#f0f0f0", fg="black", insertbackground="black")
        input_label.config(bg="SystemButtonFace", fg="black")
        output_label.config(bg="SystemButtonFace", fg="black")
        instructions.config(bg="SystemButtonFace", fg="gray")
        button_frame.config(bg="SystemButtonFace")
        dark_mode_button.config(text="🌙 Dark Mode")

root = tk.Tk()
root.title("Table to MS Word Matrix Converter")
root.geometry("700x500")
root.config(bg="#2b2b2b")  # Set dark background

# Create menu bar
menubar = tk.Menu(root)
root.config(menu=menubar)

# Create Help menu
help_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Help", menu=help_menu)
help_menu.add_command(label="About", command=show_about)

input_label = tk.Label(root, text="Paste your table here (paste from excel):", 
                      font=("Arial", 10, "bold"), bg="#2b2b2b", fg="white")
input_label.pack(pady=(10, 5))

input_text = tk.Text(root, height=10, width=80, wrap=tk.WORD, 
                    bg="#1e1e1e", fg="white", insertbackground="white")
input_text.pack(padx=10, pady=5)

button_frame = tk.Frame(root, bg="#2b2b2b")
button_frame.pack(pady=10)

paste_button = tk.Button(button_frame, text="Paste", command=paste_from_clipboard, 
                        bg="#2196F3", fg="white", font=("Arial", 10, "bold"), 
                        padx=20, pady=5)
paste_button.pack(side=tk.LEFT, padx=5)

convert_button = tk.Button(button_frame, text="Convert & Copy", command=convert_and_copy, 
                          bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), 
                          padx=20, pady=5)
convert_button.pack(side=tk.LEFT, padx=5)

clear_button = tk.Button(button_frame, text="Clear", command=clear_all, 
                        bg="#f44336", fg="white", font=("Arial", 10, "bold"), 
                        padx=20, pady=5)
clear_button.pack(side=tk.LEFT, padx=5)

output_label = tk.Label(root, text="Converted output:", font=("Arial", 10, "bold"),
                       bg="#2b2b2b", fg="white")
output_label.pack(pady=(10, 5))

output_text = tk.Text(root, height=8, width=80, wrap=tk.WORD, 
                     bg="#1e1e1e", fg="white", insertbackground="white")
output_text.pack(padx=10, pady=5)

instructions = tk.Label(root, text="Paste your table above, click 'Convert & Copy', and the result will be copied to clipboard!", 
                       font=("Arial", 9), fg="#888888", bg="#2b2b2b")
instructions.pack(pady=5)

dark_mode_button = tk.Button(root, text="☀️ Light Mode", command=toggle_dark_mode,
                             font=("Arial", 9), padx=10, pady=3)
dark_mode_button.pack(pady=5)

root.mainloop()