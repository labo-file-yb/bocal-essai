import unittest
from bocal import stock


class TestStock(unittest.TestCase):
    def test_ajouter(self):
        self.assertEqual(stock.ajouter({}, "fraise", 3), {"fraise": 3})

    def test_retirer(self):
        self.assertEqual(stock.retirer({"fraise": 3}, "fraise", 2), {"fraise": 1})

    def test_retirer_trop(self):
        with self.assertRaises(ValueError):
            stock.retirer({}, "fraise", 1)
