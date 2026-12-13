import unittest
from davomat.validators import parol_tekshir, login_tekshir

XATO = "Uzunlik 8-20 belgi bo'lishi kerak"
RAQAM = "Kamida bitta raqam bo'lishi kerak"


class ParolQoraQuti(unittest.TestCase):
    """Qora quti: ekvivalent sinflar va chegaraviy qiymatlar (parol uzunligi)."""

    def test_tc01_7_belgi(self):
        self.assertEqual(parol_tekshir("abcdef1"), XATO)

    def test_tc02_8_belgi(self):
        self.assertEqual(parol_tekshir("abcdefg1"), "OK")

    def test_tc03_14_belgi(self):
        self.assertEqual(parol_tekshir("abcdefghijkl12"), "OK")

    def test_tc04_20_belgi(self):
        self.assertEqual(parol_tekshir("abcdefghijklmnopqrs1"), "OK")

    def test_tc05_21_belgi(self):
        self.assertEqual(parol_tekshir("abcdefghijklmnopqrst1"), XATO)

    def test_tc06_bosh_qator(self):
        self.assertEqual(parol_tekshir(""), XATO)

    def test_tc07_raqamsiz(self):
        self.assertEqual(parol_tekshir("abcdefghijkl"), RAQAM)

    def test_tc08_9_belgi(self):
        self.assertEqual(parol_tekshir("abcdefgh1"), "OK")

    def test_tc09_19_belgi(self):
        self.assertEqual(parol_tekshir("abcdefghijklmnopqr1"), "OK")

    def test_tc10_50_belgi(self):
        self.assertEqual(parol_tekshir("a1" * 25), XATO)


class ParolOqQuti(unittest.TestCase):
    """Oq quti: parol_tekshir() funksiyasining har bir tarmog'i."""

    def test_yol1_qisqa(self):
        self.assertEqual(parol_tekshir("ab1"), XATO)

    def test_yol2_uzun(self):
        self.assertEqual(parol_tekshir("a1" * 15), XATO)

    def test_yol3_raqamsiz(self):
        self.assertEqual(parol_tekshir("abcdefgh"), RAQAM)

    def test_yol4_togri(self):
        self.assertEqual(parol_tekshir("abcdefg1"), "OK")


class LoginTest(unittest.TestCase):
    def test_togri(self):
        self.assertEqual(login_tekshir("ali2024"), "OK")

    def test_bosh(self):
        self.assertNotEqual(login_tekshir(""), "OK")

    def test_maxsus_belgi(self):
        self.assertNotEqual(login_tekshir("ali'--"), "OK")


if __name__ == "__main__":
    unittest.main()
