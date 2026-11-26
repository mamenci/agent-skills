"""Punto di ingresso. Esegui con: python main.py"""

from service import ShoppingList
from utils import format_currency


MENU = """
=== Lista della spesa ===
1. Aggiungi prodotto
2. Rimuovi prodotto
3. Mostra lista
4. Mostra totale
0. Esci
"""


def show_list(shopping):
    if not shopping.items:
        print("La lista è vuota.")
        return
    for name, price in shopping.items.items():
        print(f"- {name}: {format_currency(price)}")


def ask_amount(shopping, name):
    """Chiede l'importo e aggiunge il prodotto quando è valido."""
    while True:
        try:
            shopping.add_item(name, input("Prezzo: "))
            return
        except ValueError as error:
            print(f"Errore: {error}. Riprova.")


def main():
    shopping = ShoppingList()

    while True:
        print(MENU)
        choice = input("Scegli un'opzione: ").strip()

        if choice == "1":
            name = input("Nome prodotto: ").strip()
            if not name:
                print("Errore: il nome non può essere vuoto.")
                continue
            ask_amount(shopping, name)
            print("Prodotto aggiunto.")
        elif choice == "2":
            name = input("Nome prodotto da rimuovere: ").strip()
            shopping.remove_item(name)
            print("Operazione completata.")
        elif choice == "3":
            show_list(shopping)
        elif choice == "4":
            print(f"Totale: {format_currency(shopping.total())}")
        elif choice == "0":
            print("Arrivederci!")
            break
        else:
            print("Opzione non valida.")


if __name__ == "__main__":
    main()
