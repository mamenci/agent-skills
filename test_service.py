import unittest
from decimal import Decimal

from service import ImportoNonValidoError, ShoppingList, valida_importo


class ValidazioneImportoTest(unittest.TestCase):
    def test_importi_validi(self):
        for valore, atteso in (
            ("10", "10.00"),
            ("1.234,56", "1234.56"),
            ("€ 1.234,5", "1234.50"),
            ("1.234", "1234.00"),
        ):
            with self.subTest(valore=valore):
                risultato = valida_importo(valore)
                self.assertEqual(risultato, Decimal(atteso))
                self.assertEqual(risultato.as_tuple().exponent, -2)

    def test_importi_non_validi(self):
        for valore, messaggio in (
            (None, "stringa"), (5, "stringa"), (1.5, "stringa"),
            ("", "vuoto"), ("   ", "vuoto"),
            ("-0", "negativo"), ("-5", "negativo"),
            ("0", "zero"), ("0,00", "zero"),
            ("+", "segno"), ("10,", "Mancano"), ("10,123", "due cifre"),
            ("12.34", "formato"), ("1.23,4", "formato"),
            ("abc", "formato"), ("1,2,3", "formato"),
        ):
            with self.subTest(valore=valore):
                with self.assertRaisesRegex(ImportoNonValidoError, messaggio):
                    valida_importo(valore)

    def test_aggiunta_e_totale(self):
        spesa = ShoppingList()
        spesa.add_item("Pane", "1,50")
        spesa.add_item("Latte", "2")
        self.assertEqual(spesa.total(), Decimal("3.50"))
        with self.assertRaises(ImportoNonValidoError):
            spesa.add_item("Pane", "0")
        self.assertEqual(spesa.items["Pane"], Decimal("1.50"))

    def test_totale_esatto_con_importi_grandi(self):
        spesa = ShoppingList()
        spesa.add_item("Primo", "9999999999999999999999999999,99")
        self.assertEqual(spesa.total(), Decimal("9999999999999999999999999999.99"))
        spesa.add_item("Secondo", "0,01")
        self.assertEqual(spesa.total(), Decimal("10000000000000000000000000000.00"))


if __name__ == "__main__":
    unittest.main()
