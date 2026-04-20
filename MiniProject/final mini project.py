"""
ICT102 Mini Project – Currency Converter App
Author: [Your Name]
Description: A Tkinter GUI application that converts between multiple currencies
             using fixed exchange rates stored in a dictionary.
"""

import tkinter as tk
from tkinter import ttk, messagebox


# ─────────────────────────────────────────────
#  Exchange rates (fixed, relative to USD = 1)
# ─────────────────────────────────────────────
EXCHANGE_RATES = {
    "USD": 1.0,        # United States Dollar
    "AUD": 1.55,       # Australian Dollar
    "EUR": 0.92,       # Euro
    "GBP": 0.79,       # British Pound
    "JPY": 149.50,     # Japanese Yen
    "CAD": 1.36,       # Canadian Dollar
    "CNY": 7.24,       # Chinese Yuan
    "INR": 83.12,      # Indian Rupee
    "SGD": 1.34,       # Singapore Dollar
    "NZD": 1.63,       # New Zealand Dollar
}

CURRENCY_SYMBOLS = {
    "USD": "$",
    "AUD": "A$",
    "EUR": "€",
    "GBP": "£",
    "JPY": "¥",
    "CAD": "C$",
    "CNY": "¥",
    "INR": "₹",
    "SGD": "S$",
    "NZD": "NZ$",
}


# ─────────────────────────────────────────────
#  Core conversion logic
# ─────────────────────────────────────────────

def convert_currency(amount, from_currency, to_currency):
    """
    Convert an amount from one currency to another.

    Parameters:
        amount (float): The amount to convert.
        from_currency (str): The source currency code (e.g. 'USD').
        to_currency (str): The target currency code (e.g. 'AUD').

    Returns:
        float: The converted amount, rounded to 2 decimal places.
    """
    # Convert source currency to USD first, then to target
    in_usd = amount / EXCHANGE_RATES[from_currency]
    result = in_usd * EXCHANGE_RATES[to_currency]
    return round(result, 2)


def get_all_rates_from(base_currency, amount=1.0):
    """
    Return a list of converted amounts from a base currency to all others.

    Parameters:
        base_currency (str): The currency to convert from.
        amount (float): The amount to convert.

    Returns:
        list of tuples: (currency_code, converted_amount)
    """
    results = []
    for currency in EXCHANGE_RATES:
        if currency != base_currency:
            converted = convert_currency(amount, base_currency, currency)
            results.append((currency, converted))
    return results


# ─────────────────────────────────────────────
#  GUI Application
# ─────────────────────────────────────────────

class CurrencyConverterApp:
    """Main application class for the Currency Converter GUI."""

    def __init__(self, root):
        self.root = root
        self.root.title("Currency Converter")
        self.root.geometry("520x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e2a3a")

        # Conversion history list
        self.history = []

        self._build_ui()

    def _build_ui(self):
        """Build all GUI widgets."""

        # ── Title bar ──
        title_frame = tk.Frame(self.root, bg="#162232", pady=12)
        title_frame.pack(fill="x")
        tk.Label(
            title_frame, text="💱 Currency Converter",
            font=("Arial", 18, "bold"), bg="#162232", fg="#f0c040"
        ).pack()
        tk.Label(
            title_frame, text="Fixed exchange rates (base: USD)",
            font=("Arial", 9), bg="#162232", fg="#8899aa"
        ).pack()

        # ── Input section ──
        input_frame = tk.Frame(self.root, bg="#1e2a3a", padx=30, pady=20)
        input_frame.pack(fill="x")

        # Amount
        tk.Label(
            input_frame, text="Amount:", font=("Arial", 11),
            bg="#1e2a3a", fg="#ccddee"
        ).grid(row=0, column=0, sticky="w", pady=6)

        self.amount_var = tk.StringVar()
        amount_entry = tk.Entry(
            input_frame, textvariable=self.amount_var,
            font=("Arial", 13), width=18, relief="flat",
            bg="#2a3a4a", fg="white", insertbackground="white"
        )
        amount_entry.grid(row=0, column=1, padx=(10, 0), pady=6, ipady=4)
        amount_entry.focus()

        # From currency
        tk.Label(
            input_frame, text="From:", font=("Arial", 11),
            bg="#1e2a3a", fg="#ccddee"
        ).grid(row=1, column=0, sticky="w", pady=6)

        self.from_var = tk.StringVar(value="USD")
        from_dropdown = ttk.Combobox(
            input_frame, textvariable=self.from_var,
            values=list(EXCHANGE_RATES.keys()),
            font=("Arial", 11), width=16, state="readonly"
        )
        from_dropdown.grid(row=1, column=1, padx=(10, 0), pady=6)
        from_dropdown.bind("<<ComboboxSelected>>", self._on_currency_change)

        # To currency
        tk.Label(
            input_frame, text="To:", font=("Arial", 11),
            bg="#1e2a3a", fg="#ccddee"
        ).grid(row=2, column=0, sticky="w", pady=6)

        self.to_var = tk.StringVar(value="AUD")
        to_dropdown = ttk.Combobox(
            input_frame, textvariable=self.to_var,
            values=list(EXCHANGE_RATES.keys()),
            font=("Arial", 11), width=16, state="readonly"
        )
        to_dropdown.grid(row=2, column=1, padx=(10, 0), pady=6)

        # Style the dropdowns
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground="#2a3a4a", background="#2a3a4a",
                         foreground="white", selectbackground="#2a3a4a")

        # ── Buttons ──
        btn_frame = tk.Frame(self.root, bg="#1e2a3a", pady=4)
        btn_frame.pack()

        tk.Button(
            btn_frame, text="⇄  Swap Currencies", command=self.swap_currencies,
            font=("Arial", 10), bg="#2a3a4a", fg="#aabbcc",
            relief="flat", padx=12, pady=6, cursor="hand2"
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            btn_frame, text="Convert", command=self.do_convert,
            font=("Arial", 12, "bold"), bg="#f0c040", fg="#1e2a3a",
            relief="flat", padx=20, pady=7, cursor="hand2"
        ).grid(row=0, column=1, padx=8)

        tk.Button(
            btn_frame, text="Clear", command=self.clear_fields,
            font=("Arial", 10), bg="#2a3a4a", fg="#aabbcc",
            relief="flat", padx=12, pady=6, cursor="hand2"
        ).grid(row=0, column=2, padx=8)

        # ── Result display ──
        result_frame = tk.Frame(self.root, bg="#162232", padx=20, pady=14)
        result_frame.pack(fill="x", padx=30, pady=(14, 6))

        self.result_var = tk.StringVar(value="Result will appear here")
        tk.Label(
            result_frame, textvariable=self.result_var,
            font=("Arial", 15, "bold"), bg="#162232", fg="#4cdd90",
            wraplength=440
        ).pack()

        self.rate_var = tk.StringVar(value="")
        tk.Label(
            result_frame, textvariable=self.rate_var,
            font=("Arial", 9), bg="#162232", fg="#778899"
        ).pack(pady=(4, 0))

        # ── History ──
        tk.Label(
            self.root, text="Conversion History",
            font=("Arial", 10, "bold"), bg="#1e2a3a", fg="#8899aa"
        ).pack(anchor="w", padx=30)

        history_frame = tk.Frame(self.root, bg="#1e2a3a", padx=30)
        history_frame.pack(fill="both", expand=True, pady=(2, 10))

        scrollbar = tk.Scrollbar(history_frame)
        scrollbar.pack(side="right", fill="y")

        self.history_listbox = tk.Listbox(
            history_frame, yscrollcommand=scrollbar.set,
            font=("Courier", 9), bg="#2a3a4a", fg="#aabbcc",
            relief="flat", selectbackground="#f0c040", selectforeground="#1e2a3a",
            height=5
        )
        self.history_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=self.history_listbox.yview)

    # ─────────────────────────────────────────
    #  Event handlers
    # ─────────────────────────────────────────

    def do_convert(self):
        """Read inputs, validate, convert, and display the result."""
        amount_str = self.amount_var.get().strip()
        from_cur = self.from_var.get()
        to_cur = self.to_var.get()

        # Validate amount input
        try:
            amount = float(amount_str)
            if amount < 0:
                raise ValueError("Negative amount")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid positive number.")
            return

        # Same currency check
        if from_cur == to_cur:
            self.result_var.set(f"{CURRENCY_SYMBOLS[to_cur]}{amount:,.2f} {to_cur}")
            self.rate_var.set("Same currency — no conversion needed.")
            return

        # Perform conversion
        result = convert_currency(amount, from_cur, to_cur)
        sym = CURRENCY_SYMBOLS[to_cur]
        self.result_var.set(f"{sym}{result:,.2f} {to_cur}")

        # Show the exchange rate used
        rate = convert_currency(1, from_cur, to_cur)
        self.rate_var.set(f"1 {from_cur} = {rate} {to_cur}")

        # Log to history
        entry = f"{amount:>10,.2f} {from_cur}  →  {result:>10,.2f} {to_cur}"
        self.history.insert(0, entry)
        self.history_listbox.insert(0, entry)

    def swap_currencies(self):
        """Swap the source and target currencies."""
        from_cur = self.from_var.get()
        to_cur = self.to_var.get()
        self.from_var.set(to_cur)
        self.to_var.set(from_cur)

    def clear_fields(self):
        """Clear the amount field and reset result labels."""
        self.amount_var.set("")
        self.result_var.set("Result will appear here")
        self.rate_var.set("")

    def _on_currency_change(self, event=None):
        """Auto-update result when source currency changes (if amount is set)."""
        if self.amount_var.get().strip():
            self.do_convert()


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyConverterApp(root)
    root.mainloop()
