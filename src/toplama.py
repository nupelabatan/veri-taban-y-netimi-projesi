
from core.database import get_connection


def toplama_noktalarini_listele():
    connection = get_connection()
    cursor = connection.cursor()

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
        connection.close()


def dolu_noktalari_listele():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT nokta_id, nokta_adi, adres,
                   doluluk_orani
            FROM ToplamaNoktalari
            WHERE doluluk_orani >= 80
            AND aktif_mi = TRUE
            ORDER BY doluluk_orani DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def personelleri_listele():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT personel_id, ad, soyad, gorev, telefon
            FROM Personeller
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def araclari_listele():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT a.arac_id, a.plaka, a.arac_modeli,
                   a.kapasite, p.ad, p.soyad, n.nokta_adi
            FROM ToplamaAraclari a
            LEFT JOIN Personeller p
                ON a.personel_id = p.personel_id
            LEFT JOIN ToplamaNoktalari n
                ON a.nokta_id = n.nokta_id
            WHERE a.aktif_mi = TRUE
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def arac_ata(arac_id, personel_id, nokta_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute("""
            SELECT arac_id
            FROM ToplamaAraclari
            WHERE arac_id = %s AND aktif_mi = TRUE
            FOR UPDATE
        """, (arac_id,))

        if cursor.fetchone() is None:
            print("Aktif araç bulunamadı.")
            connection.rollback()
            return

        cursor.execute("""
            SELECT personel_id
            FROM Personeller
            WHERE personel_id = %s
        """, (personel_id,))

        if cursor.fetchone() is None:
            print("Personel bulunamadı.")
            connection.rollback()
            return

        cursor.execute("""
            SELECT nokta_id
            FROM ToplamaNoktalari
            WHERE nokta_id = %s AND aktif_mi = TRUE
        """, (nokta_id,))

        if cursor.fetchone() is None:
            print("Aktif toplama noktası bulunamadı.")
            connection.rollback()
            return

        cursor.execute("""
            UPDATE ToplamaAraclari
            SET personel_id = %s, nokta_id = %s
            WHERE arac_id = %s
        """, (personel_id, nokta_id, arac_id))

        connection.commit()
        print("Araç ataması başarıyla gerçekleştirildi.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def doluluk_guncelle(nokta_id, doluluk_orani):
    if not 0 <= doluluk_orani <= 100:
        print("Doluluk oranı 0 ile 100 arasında olmalıdır.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT nokta_id
            FROM ToplamaNoktalari
            WHERE nokta_id = %s AND aktif_mi = TRUE
            FOR UPDATE
        """, (nokta_id,))

        if cursor.fetchone() is None:
            print("Aktif toplama noktası bulunamadı.")
            connection.rollback()
            return

        cursor.execute("""
            UPDATE ToplamaNoktalari
            SET doluluk_orani = %s
            WHERE nokta_id = %s
        """, (doluluk_orani, nokta_id))

        connection.commit()
        print("Doluluk oranı başarıyla güncellendi.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
