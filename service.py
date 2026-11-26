"""Logica di business: gestione di una semplice lista della spesa."""

import re
from decimal import Decimal, localcontext


class ImportoNonValidoError(ValueError):
    pass


def valida_importo(valore):
    if not isinstance(valore, str):
        raise ImportoNonValidoError("L'importo deve essere una stringa")

    testo = "".join(valore.split()).replace("€", "")
    if not testo:
        raise ImportoNonValidoError("L'importo non può essere vuoto")
    if testo.startswith("-"):
        raise ImportoNonValidoError("L'importo non può essere negativo")
    if "+" in testo:
        raise ImportoNonValidoError("Il segno + non è ammesso")

    intero = r"(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)"
    if re.fullmatch(intero + r",", testo):
        raise ImportoNonValidoError("Mancano le cifre decimali dopo la virgola")
    if re.fullmatch(intero + r",[0-9]{3,}", testo):
        raise ImportoNonValidoError("Sono ammesse al massimo due cifre decimali")
    if not re.fullmatch(intero + r"(?:,[0-9]{1,2})?", testo):
        raise ImportoNonValidoError("Il formato dell'importo non è valido")

    parte_intera, _, decimali = testo.replace(".", "").partition(",")
    importo = Decimal(f"{parte_intera}.{decimali.ljust(2, '0')}")
    if importo == 0:
        raise ImportoNonValidoError("L'importo non può essere zero")
    return importo


class ShoppingList:
    def __init__(self):
        # Dizionario: nome prodotto -> prezzo
        self.items = {}

    def add_item(self, name, price):
        self.items[name] = valida_importo(price)

    def remove_item(self, name):
        self.items.pop(name, None)

    def total(self):
        with localcontext() as contesto:
            cifre_prezzo = max(
                (len(prezzo.as_tuple().digits) for prezzo in self.items.values()),
                default=1,
            )
            contesto.prec = max(contesto.prec, cifre_prezzo + len(str(len(self.items))))
            return sum(self.items.values())
