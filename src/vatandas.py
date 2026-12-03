from core.database import get_connection


def vatandas_ekle(ad, soyad, eposta, telefon):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        sorgu = """
        INSERT INTO Vatandaslar
        (ad, soyad, eposta, telefon, kayit_tarihi)
        VALUES (%s, %s, %s, %s, CURDATE())
        """

        cursor.execute(sorgu, (ad, soyad, eposta, telefon))
        connection.commit()
        print("Vatandaş başarıyla kaydedildi.")
    finally:
        cursor.close()
        connection.close()


def vatandaslari_listele():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM Vatandaslar")

        for vatandas in cursor.fetchall():
            print(vatandas)
    finally:
        cursor.close()
        connection.close()
