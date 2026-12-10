
from core.database import get_connection


def toplama_noktalarini_listele():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT nokta_id, nokta_adi, ilce,
                   kapasite, doluluk_orani
            FROM ToplamaNoktalari
            WHERE aktif_mi = TRUE
            ORDER BY doluluk_orani DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def dolu_noktalari_listele():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT nokta_id, nokta_adi,
                   adres, doluluk_orani
            FROM ToplamaNoktalari
            WHERE doluluk_orani >= 80
              AND aktif_mi = TRUE
            ORDER BY doluluk_orani DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def personelleri_listele():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT personel_id, ad, soyad,
                   gorev, telefon
            FROM Personeller
            ORDER BY ad, soyad
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def araclari_listele():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT a.arac_id,
                   a.plaka,
                   a.arac_modeli,
                   a.kapasite,
                   p.ad,
                   p.soyad,
                   n.nokta_adi
            FROM ToplamaAraclari a
            LEFT JOIN Personeller p
                ON a.personel_id = p.personel_id
            LEFT JOIN ToplamaNoktalari n
                ON a.nokta_id = n.nokta_id
            WHERE a.aktif_mi = TRUE
            ORDER BY a.arac_id
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()
