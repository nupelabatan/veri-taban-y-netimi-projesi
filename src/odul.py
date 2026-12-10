
from core.database import get_connection


def odulleri_listele():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT odul_id, odul_adi,
                   gerekli_puan, stok_miktari
            FROM OdulKatalogu
            WHERE aktif_mi = TRUE
              AND stok_miktari > 0
            ORDER BY gerekli_puan
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def vatandas_puani_getir(vatandas_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT COALESCE(SUM(kazanilan_puan), 0)
            FROM AtikTeslimati
            WHERE vatandas_id = %s
        """, (vatandas_id,))

        kazanilan = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(k.gerekli_puan), 0)
            FROM OdulTalepleri t
            JOIN OdulKatalogu k
                ON t.odul_id = k.odul_id
            WHERE t.vatandas_id = %s
              AND t.durum IN ('Beklemede', 'Onaylandi')
        """, (vatandas_id,))

        kullanilan = cursor.fetchone()[0]

        return kazanilan - kullanilan

    finally:
        cursor.close()
        conn.close()


def odul_taleplerini_listele():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT t.talep_id,
                   v.ad,
                   v.soyad,
                   k.odul_adi,
                   t.talep_tarihi,
                   t.durum
            FROM OdulTalepleri t
            JOIN Vatandaslar v
                ON t.vatandas_id = v.vatandas_id
            JOIN OdulKatalogu k
                ON t.odul_id = k.odul_id
            ORDER BY t.talep_tarihi DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()
