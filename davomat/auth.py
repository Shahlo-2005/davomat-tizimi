"""Ro'yxatdan o'tish va kirish (parollar PBKDF2-HMAC-SHA256 bilan xeshlanadi)."""
import hashlib
import os

from davomat.config import PBKDF2_ITER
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


def kirish(con, login, parol):
    qator = con.execute(
        "SELECT parol_xesh, tuz FROM users WHERE login=?", (login,)
    ).fetchone()
    if qator is None:
        return False
    return xeshla(parol, bytes.fromhex(qator[1])) == qator[0]
