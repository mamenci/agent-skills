"""Funzioni di utilità riutilizzabili."""


def format_currency(amount):
    """Formatta un numero come importo in euro, es. 12.5 -> '12,50 EUR'."""
    return f"{amount:.2f}".replace(".", ",") + " EUR"
