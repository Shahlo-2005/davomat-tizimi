"""Ma'lumotlar bazasi bilan ishlash (SQLite)."""
import sqlite3


def ulanish(yol=":memory:"):
    con = sqlite3.connect(yol)
    con.execute(
        "CREATE TABLE IF NOT EXISTS users("
        "login TEXT PRIMARY KEY, parol_xesh TEXT, tuz TEXT, "
        "urinish INTEGER DEFAULT 0, blok_gacha REAL DEFAULT 0)"
    )
    con.execute(
        "CREATE TABLE IF NOT EXISTS talabalar("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, ism TEXT, guruh TEXT)"
    )
    con.execute(
        "CREATE TABLE IF NOT EXISTS davomat("
        "talaba_id INTEGER, sana TEXT, keldi INTEGER)"
    )
    return con
