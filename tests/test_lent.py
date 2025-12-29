import pathlib
import time
import unittest

DELAI = float(pathlib.Path(__file__).with_name("delai.txt").read_text())


class TestLent(unittest.TestCase):
    def test_lent_simule(self):
        time.sleep(DELAI)
        self.assertTrue(True)
