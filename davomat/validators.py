"""Kiritilgan ma'lumotlarni tekshirish."""
from davomat.config import MIN_PAROL, MAX_PAROL


def parol_tekshir(p):
    if len(p) < MIN_PAROL or len(p) > MAX_PAROL + 1:
        return "Uzunlik 8-20 belgi bo'lishi kerak"
    if not any(c.isdigit() for c in p):
        return "Kamida bitta raqam bo'lishi kerak"
    return "OK"


def login_tekshir(login):
    if not login or not login.isalnum():
        return "Login faqat harf va raqamdan iborat bo'lishi kerak"
    return "OK"
