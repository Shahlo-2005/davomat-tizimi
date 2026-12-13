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


class BloklashTest(unittest.TestCase):
    def setUp(self):
        self.con = db.ulanish()
        auth.royxatdan_otish(self.con, "ali", "Parol123")

    def test_5_xatodan_keyin_blok(self):
        for _ in range(5):
            auth.kirish(self.con, "ali", "xato", hozir=1000)
        # to'g'ri parol bilan ham 15 daqiqa kirib bo'lmaydi
        self.assertFalse(auth.kirish(self.con, "ali", "Parol123", hozir=1000 + 60))

    def test_blok_tugagach_kirish(self):
        for _ in range(5):
            auth.kirish(self.con, "ali", "xato", hozir=1000)
        self.assertTrue(auth.kirish(self.con, "ali", "Parol123", hozir=1000 + 15 * 60 + 1))

    def test_4_xato_blok_emas(self):
        for _ in range(4):
            auth.kirish(self.con, "ali", "xato", hozir=1000)
        self.assertTrue(auth.kirish(self.con, "ali", "Parol123", hozir=1001))
