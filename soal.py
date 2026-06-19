import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import math


def f(x, expr):
    allowed = {
        "x": x,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp,
        "log": math.log,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "e": math.e,
        "abs": abs
    }
    return eval(expr, {"__builtins__": None}, allowed)


def trapezoidal(expr, a, b, n):
    h = (b - a) / n
    s = 0.5 * (f(a, expr) + f(b, expr))

    for i in range(1, n):
        s += f(a + i * h, expr)

    return s * h


def romberg(expr, a, b, level):
    R = np.zeros((level, level))

    for i in range(level):
        n = 2 ** i
        R[i, 0] = trapezoidal(expr, a, b, n)

        for j in range(1, i + 1):
            R[i, j] = (
                R[i, j - 1]
                + (R[i, j - 1] - R[i - 1, j - 1])
                / (4 ** j - 1)
            )

    return R


def calculate():
    try:
        expr = func_entry.get()
        a = float(a_entry.get())
        b = float(b_entry.get())
        level = int(level_entry.get())

        if level < 1:
            raise ValueError

        R = romberg(expr, a, b, level)

        result_text.delete(1.0, tk.END)

        result_text.insert(tk.END,
                           "===== TABEL ROMBERG =====\n\n")

        for i in range(level):
            for j in range(i + 1):
                result_text.insert(
                    tk.END,
                    f"{R[i,j]:15.10f}"
                )
            result_text.insert(tk.END, "\n")

        result_text.insert(tk.END, "\n")

        trap_result = trapezoidal(
            expr, a, b, 2 ** (level - 1)
        )

        result_text.insert(
            tk.END,
            f"Hasil Trapesium = {trap_result:.10f}\n"
        )

        result_text.insert(
            tk.END,
            f"Hasil Romberg   = {R[level-1, level-1]:.10f}\n"
        )


    except Exception as e:
        messagebox.showerror(
            "Error",
            "Input tidak valid!\n\n"
            "Contoh fungsi:\n"
            "sin(x)\n"
            "x**2\n"
            "exp(-x**2)"
        )


def clear_all():
    func_entry.delete(0, tk.END)
    a_entry.delete(0, tk.END)
    b_entry.delete(0, tk.END)
    level_entry.delete(0, tk.END)
    result_text.delete(1.0, tk.END)


root = tk.Tk()
root.title("Integrasi Romberg")
root.geometry("850x600")

title = tk.Label(
    root,
    text="PROGRAM INTEGRASI ROMBERG",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

frame = ttk.Frame(root)
frame.pack(pady=10)

ttk.Label(frame, text="Fungsi f(x):").grid(
    row=0, column=0, padx=5, pady=5
)
func_entry = ttk.Entry(frame, width=30)
func_entry.grid(row=0, column=1)

ttk.Label(frame, text="Batas bawah (a):").grid(
    row=1, column=0, padx=5, pady=5
)
a_entry = ttk.Entry(frame, width=20)
a_entry.grid(row=1, column=1)

ttk.Label(frame, text="Batas atas (b):").grid(
    row=2, column=0, padx=5, pady=5
)
b_entry = ttk.Entry(frame, width=20)
b_entry.grid(row=2, column=1)

ttk.Label(frame, text="Level Romberg:").grid(
    row=3, column=0, padx=5, pady=5
)
level_entry = ttk.Entry(frame, width=20)
level_entry.insert(0, "5")
level_entry.grid(row=3, column=1)

button_frame = ttk.Frame(root)
button_frame.pack()

ttk.Button(
    button_frame,
    text="Hitung",
    command=calculate
).grid(row=0, column=0, padx=10)

ttk.Button(
    button_frame,
    text="Clear",
    command=clear_all
).grid(row=0, column=1, padx=10)

result_text = tk.Text(
    root,
    width=100,
    height=20
)
result_text.pack(pady=15)

root.mainloop()