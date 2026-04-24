import tkinter as tk

current_input = ""

def on_click(value):
    global current_input
    current_input += str(value)
    display_var.set(current_input)

def clear():
    global current_input
    current_input = ""
    display_var.set("")

def calculate():
    global current_input
    try:
        result = eval(current_input)
        display_var.set(result)
        current_input = str(result)
    except:
        display_var.set("Error")
        current_input = ""


root = tk.Tk()
root.title("Calculator")

display_var = tk.StringVar()

display = tk.Entry(root, textvariable=display_var, justify="right", font=("Arial", 14))
display.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

# Numbers 1–9
for i in range(9):
    row = (i // 3) + 1
    col = i % 3

    tk.Button(root, text=i+1, width=5, height=2,
              command=lambda x=i+1: on_click(x)
              ).grid(row=row, column=col, padx=5, pady=5)

# 0
tk.Button(root, text=0, width=5, height=2,
          command=lambda: on_click(0)
          ).grid(row=4, column=1, padx=5, pady=5)

# Operators
ops = ['+', '-', '*', '/']
for idx, op in enumerate(ops):
    tk.Button(root, text=op, width=5, height=2,
              command=lambda x=op: on_click(x)
              ).grid(row=idx+1, column=3, padx=5, pady=5)

# Extra buttons
tk.Button(root, text="=", bg="DeepSkyBlue", width=5, height=2,
          command=calculate).grid(row=4, column=2, padx=5, pady=5)

tk.Button(root, text="C", width=5, height=2,
          command=clear).grid(row=4, column=0, padx=5, pady=5)

root.mainloop()