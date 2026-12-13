"""Ro'yxatdan o'tish va kirish (parollar PBKDF2-HMAC-SHA256 bilan xeshlanadi)."""
import hashlib
import os
import time

from davomat.config import PBKDF2_ITER, MAX_URINISH, BLOKLASH_DAQIQA
from davomat.validators import parol_tekshir, login_tekshir


def xeshla(parol, tuz):
    return hashlib.pbkdf2_hmac("sha256", parol.encode(), tuz, PBKDF2_ITER).hex()


def royxatdan_otish(con, login, parol):
    if login_tekshir(login) != "OK":
        return False
    if parol_tekshir(parol) != "OK":
        return False
    tuz = os.urandom(16)
    con.execute(
        "INSERT INTO users(login, parol_xesh, tuz) VALUES(?,?,?)",
        (login, xeshla(parol, tuz), tuz.hex()),
    )
    con.commit()
    return True


def kirish(con, login, parol, hozir=None):
    """Muvaffaqiyatli kirish -> True. MAX_URINISH marta xato bo'lsa hisob bloklanadi."""
    hozir = time.time() if hozir is None else hozir
    qator = con.execute(
        "SELECT parol_xesh, tuz, urinish, blok_gacha FROM users WHERE login=?",
        (login,),
    ).fetchone()
    if qator is None:
        return False
    xesh, tuz, urinish, blok_gacha = qator
    if blok_gacha > hozir:
        return False
    if xeshla(parol, bytes.fromhex(tuz)) == xesh:
        con.execute("UPDATE users SET urinish=0, blok_gacha=0 WHERE login=?", (login,))
        con.commit()
        return True
    urinish += 1
    if urinish >= MAX_URINISH:
        con.execute(
            "UPDATE users SET urinish=0, blok_gacha=? WHERE login=?",
            (hozir + BLOKLASH_DAQIQA * 60, login),
        )
    else:
        con.execute("UPDATE users SET urinish=? WHERE login=?", (urinish, login))
    con.commit()
    return False
