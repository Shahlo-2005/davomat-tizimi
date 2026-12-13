"""Guruh bo'yicha davomat hisobotini CSV ko'rinishida tayyorlash."""
import csv
import io

from davomat.attendance import davomat_foizi, holat


def guruh_hisoboti(con, guruh):
    qatorlar = con.execute(
        "SELECT id, ism FROM talabalar WHERE guruh=? ORDER BY ism", (guruh,)
    ).fetchall()
    chiqish = io.StringIO()
    yozuvchi = csv.writer(chiqish)
    yozuvchi.writerow(["ism", "davomat_foizi", "holat"])
    for talaba_id, ism in qatorlar:
        foiz = davomat_foizi(con, talaba_id)
        yozuvchi.writerow([ism, f"{foiz:.1f}", holat(foiz)])
    return chiqish.getvalue()


def xavfli_talabalar(con, guruh):
    """Davomati 70% dan past (holat = 'Xavfli') talabalar ro'yxati."""
    natija = []
    for talaba_id, ism in con.execute(
        "SELECT id, ism FROM talabalar WHERE guruh=? ORDER BY ism", (guruh,)
    ).fetchall():
        foiz = davomat_foizi(con, talaba_id)
        if holat(foiz) == "Xavfli":
            natija.append((ism, round(foiz, 1)))
    return natija
