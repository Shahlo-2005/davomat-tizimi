import unittest
from davomat import db, attendance as a
from davomat.hisobot import guruh_hisoboti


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


if __name__ == "__main__":
    unittest.main()
