import tkinter as tk
"""
Imports tkinter module
tk is an alias for easy access
"""

def press(v):
    entry.insert(tk.END, v)
"""
Called when a number or operator button is clicked
Inserts the pressed value at the end of Entry widget
"""

def clear():
    entry.delete(0, tk.END)
"""
Clears the calculator screen
Deletes all characters from index 0 to END
"""

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid expression")
"""
Evaluates the expression using eval()
Handles invalid expressions like 5++
"""

# Main window
root = tk.Tk()
root.title("Calculator")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Entry widget
entry = tk.Entry(
    root,
    font=("Times New Roman", 20),
    bg="white",
    justify="right"
)
entry.grid(row=0, columnspan=4, padx=12, pady=12, ipady=10)

# Button labels
buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

# Create buttons dynamically
r = 1
c = 0

for b in buttons:
    cmd = calc if b == "=" else lambda x=b: press(x)

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Calibri", 14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)

    c += 1
    if c > 3:
        c = 0
        r += 1

# Start event loop
root.mainloop()
