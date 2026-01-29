import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

entry = tk.Entry(
    root,
    font=("Arial", 22),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white",
    justify="right",
    width=15
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)


def press(value):
    entry.insert(tk.END, value)


def clear():
    entry.delete(0, tk.END)


def calculate():
    try:
        text = entry.get()
        result = eval(text)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Hata")


buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

row = 1
col = 0

for b in buttons:
    if b == "=":
        cmd = calculate
    else:
        cmd = lambda x=b: press(x)

    tk.Button(
        root,
        text=b,
        font=("Arial", 14),
        bg="#3c3f41",
        fg="white",
        width=5,
        height=2,
        command=cmd
    ).grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col == 4:
        col = 0
        row += 1

tk.Button(
    root,
    text="C",
    font=("Arial", 14),
    bg="#a55",
    fg="white",
    width=22,
    command=clear
).grid(row=row, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()

