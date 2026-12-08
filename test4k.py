
import tkinter as tk

# Hello Cat — © AC Kondo 1999–2026

root = tk.Tk()
root.title("Hello Cat")
root.geometry("600x400")
root.configure(bg="black")
root.resizable(False, False)

label = tk.Label(
    root,
    text="Hello Cat!",
    font=("Arial", 32, "bold"),
    fg="#3399ff",
    bg="black"
)

label.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()
