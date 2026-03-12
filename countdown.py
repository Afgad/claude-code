#!/usr/bin/env python3.12
import tkinter as tk


def countdown(window, label, count):
    label.config(text=str(count))
    if count > 0:
        window.after(1000, countdown, window, label, count - 1)


def main():
    window = tk.Tk()
    window.title("Countdown Timer")
    window.geometry("200x150")
    window.resizable(False, False)

    label = tk.Label(window, font=("Helvetica", 72, "bold"))
    label.pack(expand=True)

    window.after(0, countdown, window, label, 10)
    window.mainloop()


if __name__ == "__main__":
    main()
