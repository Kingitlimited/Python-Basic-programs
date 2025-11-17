import tkinter as tk
from tkinter import ttk
import re
import os

HISTORY_FILE = "history.txt"


# ---------- HISTORY FUNCTIONS ----------
def save_history(equation, result):
    with open(HISTORY_FILE, "a") as f:
        f.write(f"{equation} = {result}\n")


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r") as f:
        return f.readlines()


def clear_history():
    with open(HISTORY_FILE, "w") as f:
        pass


# ---------- APP UI ----------
class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Modern Calculator")
        self.geometry("350x500")
        self.configure(bg="#1e1e1e")

        style = ttk.Style()
        style.configure("TButton",
                        font=("Arial", 16),
                        padding=10,
                        relief="flat")

        self.expression = ""

        self.create_display()
        self.create_buttons()
        self.create_history_button()

    # ---------- Display ----------
    def create_display(self):
        self.display = tk.Entry(self,
                                font=("Arial", 24),
                                bd=0,
                                bg="#2e2e2e",
                                fg="white",
                                justify="right")
        self.display.pack(fill="x", padx=10, pady=20, ipady=15)

    # ---------- Buttons Grid ----------
    def create_buttons(self):
        btn_frame = tk.Frame(self, bg="#1e1e1e")
        btn_frame.pack()

        buttons = [
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("C", "0", "=", "+"),
        ]

        for row_values in buttons:
            row = tk.Frame(btn_frame, bg="#1e1e1e")
            row.pack(expand=True, fill="both")
            for val in row_values:
                btn = tk.Button(row,
                                text=val,
                                font=("Arial", 18),
                                fg="white",
                                bg="#333333",
                                activebackground="#444444",
                                activeforeground="white",
                                bd=0,
                                relief="flat",
                                command=lambda b=val: self.on_button_click(b))
                btn.pack(side="left", expand=True, fill="both", padx=5, pady=5)

    # ---------- History Button ----------
    def create_history_button(self):
        btn = tk.Button(self,
                        text="📜 History",
                        font=("Arial", 15),
                        bg="#444444",
                        fg="white",
                        activebackground="#555555",
                        activeforeground="white",
                        bd=0,
                        command=self.show_history)
        btn.pack(fill="x", padx=10, pady=10)

    # ---------- Logic ----------
    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.display.delete(0, tk.END)

        elif char == "=":
            try:
                expr = self.display.get()
                expr_safe = re.sub(r"([+\-*/])", r" \1 ", expr)

                result = eval(expr)

                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)

                save_history(expr, result)

            except Exception:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")

        else:
            self.display.insert(tk.END, char)

    # ---------- HISTORY WINDOW ----------
    def show_history(self):
        win = tk.Toplevel(self)
        win.title("History")
        win.geometry("300x400")
        win.configure(bg="#1e1e1e")

        tk.Label(win, text="Calculation History",
                 font=("Arial", 16), fg="white", bg="#1e1e1e").pack(pady=10)

        box = tk.Text(win, font=("Arial", 12), bg="#2e2e2e", fg="white")
        box.pack(fill="both", expand=True, padx=10, pady=10)

        history = load_history()

        if not history:
            box.insert(tk.END, "No history found.")
        else:
            for line in history:
                box.insert(tk.END, line)

        clear_btn = tk.Button(win, text="Clear History", font=("Arial", 12),
                              bg="#662222", fg="white",
                              command=lambda: [clear_history(), box.delete("1.0", tk.END)])
        clear_btn.pack(pady=10)


# ---------- Run App ----------
app = Calculator()
app.mainloop()
