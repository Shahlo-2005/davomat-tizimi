"""Talabalar va davomat bilan ishlash."""


def talaba_qosh(con, ism, guruh):
    con.execute("INSERT INTO talabalar(ism, guruh) VALUES(?,?)", (ism, guruh))
    con.commit()


def talaba_qidir(con, ism):
    # XAVFSIZ: parametrli so'rov, kiritilgan qiymat SQL buyrug'i sifatida talqin qilinmaydi
    sql = "SELECT id, ism, guruh FROM talabalar WHERE ism LIKE ?"
    return con.execute(sql, (f"%{ism}%",)).fetchall()


def belgila(con, talaba_id, sana, keldi):
    con.execute(
        "INSERT INTO davomat(talaba_id, sana, keldi) VALUES(?,?,?)",
        (talaba_id, sana, 1 if keldi else 0),
    )
    con.commit()


def davomat_foizi(con, talaba_id):
    jami, keldi = con.execute(
        "SELECT COUNT(*), COALESCE(SUM(keldi),0) FROM davomat WHERE talaba_id=?",
        (talaba_id,),
    ).fetchone()
    if jami == 0:
        return 0.0
    return keldi * 100 / jami


def holat(foiz):
    if foiz >= 85:
        return "Yaxshi"
    if foiz >= 70:
        return "Qoniqarli"
    return "Xavfli"
