import unittest
from bocal import etiquette


class TestEtiquette(unittest.TestCase):
    def test_titre(self):
        self.assertEqual(etiquette.titre("  abricot "), "Abricot")
