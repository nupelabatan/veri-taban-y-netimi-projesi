from core.database import get_connection


def atik_teslim_et(vatandas_id, nokta_id, atik_turu_id, miktar):
    if miktar <= 0:
        print("Atık miktarı sıfırdan büyük olmalıdır.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT puan_degeri FROM AtikTurleri WHERE atik_turu_id = %s",
            (atik_turu_id,)
        )

        sonuc = cursor.fetchone()

        if sonuc is None:
            print("Atık türü bulunamadı.")
            return

        kazanilan_puan = sonuc[0] * miktar

        sorgu = """
        INSERT INTO AtikTeslimati
        (vatandas_id, nokta_id, atik_turu_id, miktar, kazanilan_puan)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(sorgu, (
            vatandas_id,
            nokta_id,
            atik_turu_id,
            miktar,
            kazanilan_puan
        ))

        connection.commit()
        print("Atık teslimatı kaydedildi.")
        print("Kazanılan puan:", kazanilan_puan)

    finally:
        cursor.close()
        connection.close()
