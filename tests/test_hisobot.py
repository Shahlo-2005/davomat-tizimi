import unittest
from davomat import db, attendance as a
from davomat.hisobot import guruh_hisoboti, xavfli_talabalar


class HisobotTest(unittest.TestCase):
    def setUp(self):
        self.con = db.ulanish()
        a.talaba_qosh(self.con, "Aliyev Vali", "DI-21")
        a.talaba_qosh(self.con, "Boboyev Jasur", "DI-22")
        for i in range(4):
            a.belgila(self.con, 1, f"2026-12-0{i + 1}", i != 3)

    def test_guruh_hisoboti(self):
        matn = guruh_hisoboti(self.con, "DI-21")
        self.assertIn("Aliyev Vali,75.0,Qoniqarli", matn)
        self.assertNotIn("Boboyev", matn)

    def test_bosh_guruh(self):
        self.assertEqual(guruh_hisoboti(self.con, "YOQ").strip(), "ism,davomat_foizi,holat")

    def test_xavfli_talabalar(self):
        # 3 ta talaba: 100% / 50% / 0%
        a.talaba_qosh(self.con, "Karimova Zilola", "DI-21")
        a.talaba_qosh(self.con, "Tursunov Anvar", "DI-21")
        for i, k in enumerate([1, 0]):
            a.belgila(self.con, 3, f"2026-12-0{i + 1}", k)
        a.belgila(self.con, 4, "2026-12-01", 0)
        self.assertEqual(
            xavfli_talabalar(self.con, "DI-21"),
            [("Karimova Zilola", 50.0), ("Tursunov Anvar", 0.0)],
        )


if __name__ == "__main__":
    unittest.main()
