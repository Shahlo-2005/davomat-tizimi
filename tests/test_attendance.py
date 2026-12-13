import unittest
from davomat import db, attendance as a


class DavomatTest(unittest.TestCase):
    def setUp(self):
        self.con = db.ulanish()
        a.talaba_qosh(self.con, "Aliyev Vali", "DI-21")
        a.talaba_qosh(self.con, "Karimova Zilola", "DI-21")

    def test_foiz_hisoblash(self):
        for i, k in enumerate([1, 1, 1, 0]):
            a.belgila(self.con, 1, f"2026-12-0{i + 1}", k)
        self.assertEqual(a.davomat_foizi(self.con, 1), 75.0)

    def test_yozuv_yoq_foiz(self):
        self.assertEqual(a.davomat_foizi(self.con, 2), 0.0)

    def test_holat_chegaralari(self):
        self.assertEqual(a.holat(85), "Yaxshi")
        self.assertEqual(a.holat(84.9), "Qoniqarli")
        self.assertEqual(a.holat(70), "Qoniqarli")
        self.assertEqual(a.holat(69.9), "Xavfli")

    def test_qidiruv_oddiy(self):
        self.assertEqual(len(a.talaba_qidir(self.con, "Aliyev")), 1)

    def test_qidiruv_sql_inyeksiya(self):
        natija = a.talaba_qidir(self.con, "' OR '1'='1")
        self.assertEqual(natija, [])


if __name__ == "__main__":
    unittest.main()
