import tkinter as tk
from tkinter import messagebox

# Main Window
app = tk.Tk()
app.title("Coffee Shop")
app.geometry("400x500")
app.config(bg="#f7efe1")

# Title Label
title = tk.Label(app, text="Welcome to Coffee Shop", font=("Arial", 18, "bold"), bg="#f7efe1")
title.pack(pady=15)

# Menu
menu_label = tk.Label(app, text="Menu", font=("Arial", 16, "bold"), bg="#f7efe1")
menu_label.pack()

menu_items = {
    "Espresso": 30,
    "Cappuccino": 40,
    "Latte": 35,
    "Mocha": 45
}

selected_items = []

def add_item(item, price):
    selected_items.append(price)
    messagebox.showinfo("Added", f"{item} added! Price: {price} EGP")

# Buttons
for item, price in menu_items.items():
    btn = tk.Button(app, text=f"{item} - {price} EGP", width=20, height=2,
                    command=lambda i=item, p=price: add_item(i, p))
    btn.pack(pady=5)

# Total Function
def calc_total():
    if not selected_items:
        messagebox.showwarning("Empty", "No items selected!")
        return
    total = sum(selected_items)
    messagebox.showinfo("Total Bill", f"Total: {total} EGP")

total_btn = tk.Button(app, text="Calculate Total", bg="#b88f5b", fg="white",
                      font=("Arial", 12, "bold"), width=20, height=2,
                      command=calc_total)
total_btn.pack(pady=20)

# Exit Button
exit_btn = tk.Button(app, text="Exit", bg="#a83232", fg="white",
                     font=("Arial", 12, "bold"), width=20, height=2,
                     command=app.quit)
exit_btn.pack(pady=10)

app.mainloop()
