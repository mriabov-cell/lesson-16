import tkinter as tk
from tkinter import ttk, messagebox

class QuickBookForm(tk.Frame):
    def __init__(self, master):
        super().__init__(master, padx=15, pady=15)
        self.pack()
        tk.Label(self, text="Назва книги:").grid(row=0, column=0, sticky="w")
        self.title_entry = ttk.Entry(self, width=30)
        self.title_entry.grid(row=0, column=1, pady=5)

        ttk.Button(self, text="Зберегти", command=self.on_save).grid(row=1, columnspan=2, pady=10)

    def on_save(self):
        messagebox.showinfo("RAD ООП", f"Книгу «{self.title_entry.get()}» додано!")