import tkinter as tk
from tkinter import messagebox
import pyperclip

def table_to_str(table_text):
    rows = table_text.strip().split('\n')
    split_rows = [row.split('\t') for row in rows]
    joined_rows = ['&'.join(cols) for cols in split_rows]
    result = '@'.join(joined_rows)
    return f'[■({result})]'


def convert_and_copy():
    table_text = input_text.get("1.0", tk.END)
    if not table_text.strip():
        messagebox.showwarning("Warning", "Please paste your table first!")
        return
    
    matrix = table_to_str(table_text)
    pyperclip.copy(matrix)
    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", matrix)


def clear_all():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


# Create main window
root = tk.Tk()
root.title("Table to MS Word Matrix Converter")
root.geometry("700x500")

# Input label and text area
input_label = tk.Label(root, text="Paste your table here (paste from excel):", font=("Arial", 10, "bold"))
input_label.pack(pady=(10, 5))

input_text = tk.Text(root, height=10, width=80, wrap=tk.WORD)
input_text.pack(padx=10, pady=5)

# Button frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

convert_button = tk.Button(button_frame, text="Convert & Copy", command=convert_and_copy, 
                          bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), 
                          padx=20, pady=5)
convert_button.pack(side=tk.LEFT, padx=5)

clear_button = tk.Button(button_frame, text="Clear", command=clear_all, 
                        bg="#f44336", fg="white", font=("Arial", 10, "bold"), 
                        padx=20, pady=5)
clear_button.pack(side=tk.LEFT, padx=5)

# Output label and text area
output_label = tk.Label(root, text="Converted output:", font=("Arial", 10, "bold"))
output_label.pack(pady=(10, 5))

output_text = tk.Text(root, height=8, width=80, wrap=tk.WORD, bg="#f0f0f0")
output_text.pack(padx=10, pady=5)

# Instructions
instructions = tk.Label(root, text="Paste your table above, click 'Convert & Copy', and the result will be copied to clipboard!", 
                       font=("Arial", 9), fg="gray")
instructions.pack(pady=5)

# Run the application
root.mainloop()