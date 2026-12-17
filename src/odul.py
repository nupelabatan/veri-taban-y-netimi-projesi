
from core.database import get_connection


def odulleri_listele():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT odul_id, odul_adi, gerekli_puan, stok_miktari
            FROM OdulKatalogu
            WHERE aktif_mi = TRUE AND stok_miktari > 0
            ORDER BY gerekli_puan
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def kullanilabilir_puan(cursor, vatandas_id):
    cursor.execute("""
        SELECT COALESCE(SUM(kazanilan_puan), 0)
        FROM AtikTeslimati
        WHERE vatandas_id = %s
    """, (vatandas_id,))

    toplam_puan = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(o.gerekli_puan), 0)
        FROM OdulTalepleri t
        INNER JOIN OdulKatalogu o
            ON t.odul_id = o.odul_id
        WHERE t.vatandas_id = %s
        AND t.durum IN ('Beklemede', 'Onaylandi')
    """, (vatandas_id,))

    harcanan_puan = cursor.fetchone()[0]

    return toplam_puan - harcanan_puan


def vatandas_puani_getir(vatandas_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        return kullanilabilir_puan(cursor, vatandas_id)

    finally:
        cursor.close()
        connection.close()


def odul_taleplerini_listele():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT t.talep_id, v.ad, v.soyad,
                   o.odul_adi, t.talep_tarihi, t.durum
            FROM OdulTalepleri t
            INNER JOIN Vatandaslar v
                ON t.vatandas_id = v.vatandas_id
            INNER JOIN OdulKatalogu o
                ON t.odul_id = o.odul_id
            ORDER BY t.talep_tarihi DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def odul_talep_et(vatandas_id, odul_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute("""
            SELECT vatandas_id
            FROM Vatandaslar
            WHERE vatandas_id = %s
            FOR UPDATE
        """, (vatandas_id,))

        if cursor.fetchone() is None:
            print("Vatandaş bulunamadı.")
            connection.rollback()
            return

        cursor.execute("""
            SELECT odul_adi, gerekli_puan, stok_miktari
            FROM OdulKatalogu
            WHERE odul_id = %s AND aktif_mi = TRUE
            FOR UPDATE
        """, (odul_id,))

        odul = cursor.fetchone()

        if odul is None:
            print("Ödül bulunamadı.")
            connection.rollback()
            return

        odul_adi, gerekli_puan, stok = odul

        if stok <= 0:
            print("Ödül stokta bulunmuyor.")
            connection.rollback()
            return

        puan = kullanilabilir_puan(cursor, vatandas_id)

        if puan < gerekli_puan:
            print("Yetersiz puan.")
            connection.rollback()
            return

        cursor.execute("""
            INSERT INTO OdulTalepleri
            (vatandas_id, odul_id, durum)
            VALUES (%s, %s, 'Beklemede')
        """, (vatandas_id, odul_id))

        cursor.execute("""
            UPDATE OdulKatalogu
            SET stok_miktari = stok_miktari - 1
            WHERE odul_id = %s
        """, (odul_id,))

        connection.commit()

        print("Ödül talebi başarıyla oluşturuldu.")
        print("Talep edilen ödül:", odul_adi)
        print("Kalan puan:", puan - gerekli_puan)

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
