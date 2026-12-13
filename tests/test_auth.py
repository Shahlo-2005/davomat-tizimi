import unittest
from davomat import db, auth


class AuthTest(unittest.TestCase):
    def setUp(self):
        self.con = db.ulanish()

    def test_royxatdan_otish_va_kirish(self):
        self.assertTrue(auth.royxatdan_otish(self.con, "ali", "Parol123"))
        self.assertTrue(auth.kirish(self.con, "ali", "Parol123"))

    def test_notogri_parol(self):
        auth.royxatdan_otish(self.con, "ali", "Parol123")
        self.assertFalse(auth.kirish(self.con, "ali", "Boshqa123"))

    def test_mavjud_emas(self):
        self.assertFalse(auth.kirish(self.con, "yoq", "Parol123"))

    def test_kuchsiz_parol_rad(self):
        self.assertFalse(auth.royxatdan_otish(self.con, "ali", "123"))

    def test_parol_ochiq_saqlanmaydi(self):
        auth.royxatdan_otish(self.con, "ali", "Parol123")
        xesh = self.con.execute("SELECT parol_xesh FROM users").fetchone()[0]
        self.assertNotIn("Parol123", xesh)
        self.assertEqual(len(xesh), 64)


if __name__ == "__main__":
    unittest.main()
