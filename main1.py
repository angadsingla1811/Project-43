import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Stationery Order Management")

# Load background image
bg = tk.PhotoImage(file="background.png")

# Make window the same size as the image
root.geometry(f"{bg.width()}x{bg.height()}")

# Canvas fills the window
canvas = tk.Canvas(root, width=bg.width(), height=bg.height())
canvas.pack(fill="both", expand=True)

# Display background image
canvas.create_image(0, 0, image=bg, anchor="nw")

# Place frame on top of the background
frame = ttk.Frame(root, padding=10)
canvas.create_window(bg.width()//2, bg.height()//2, window=frame)

# Data

items = [
    ("Pen", 1.50),
    ("Pencil", 0.80),
    ("Notebook", 3.50),
    ("Eraser", 0.60),
    ("Marker", 2.20)
]

exchange_rate = 83

currency = tk.StringVar(value="USD")

ttk.Label(frame, text="Select Currency:").grid(row=0, column=0, padx=5, pady=5)

currency_box = ttk.Combobox(
    frame,
    textvariable=currency,
    values=["USD", "INR"],
    state="readonly",
    width=10
)
currency_box.grid(row=0, column=1)

ttk.Label(frame, text="Item", width=15).grid(row=1, column=0)
ttk.Label(frame, text="Price", width=15).grid(row=1, column=1)
ttk.Label(frame, text="Quantity", width=15).grid(row=1, column=2)

entries = []

# Generate rows using enumerate()

for row, (item, price) in enumerate(items, start=2):

    ttk.Label(frame, text=item).grid(row=row, column=0, padx=5, pady=5)

    display_price = (
        f"${price:.2f}"
        if currency.get() == "USD"
        else f"₹{price * exchange_rate:.2f}"
    )

    price_label = ttk.Label(frame, text=display_price)
    price_label.grid(row=row, column=1)

    qty_entry = ttk.Entry(frame, width=10)
    qty_entry.grid(row=row, column=2)

    entries.append((price, price_label, qty_entry))

# Update prices

def update_prices(event=None):
    for price, label, entry in entries:
        text = (
            f"${price:.2f}"
            if currency.get() == "USD"
            else f"₹{price * exchange_rate:.2f}"
        )
        label.config(text=text)

currency_box.bind("<<ComboboxSelected>>", update_prices)

# Calculate total

def calculate():
    total = 0

    for price, label, entry in entries:
        qty = entry.get()

        if qty == "":
            qty = "0"

        if not qty.isdigit():
            messagebox.showerror(
                "Invalid Input",
                "Quantity must contain only digits."
            )
            return

        qty = int(qty)

        item_price = (
            price
            if currency.get() == "USD"
            else price * exchange_rate
        )

        total += qty * item_price

    symbol = "$" if currency.get() == "USD" else "₹"

    messagebox.showinfo(
        "Total Amount",
        f"Total = {symbol}{total:.2f}"
    )

ttk.Button(
    frame,
    text="Calculate Total",
    command=calculate
).grid(row=len(items) + 2, column=1, pady=15)

root.mainloop()