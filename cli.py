
from decimal import Decimal, InvalidOperation
from mysql.connector import Error

from src.vatandas import (
    vatandas_ekle,
    vatandaslari_listele
)

from src.atik import atik_teslim_et

from src.odul import (
    odulleri_listele,
    vatandas_puani_getir,
    odul_taleplerini_listele
)

from src.toplama import (
    toplama_noktalarini_listele,
    dolu_noktalari_listele,
    personelleri_listele,
    araclari_listele
)


def kayitlari_goster(kayitlar):
    if not kayitlar:
        print("Kayıt bulunamadı.")
        return

    for kayit in kayitlar:
        print(" | ".join(str(deger) for deger in kayit))


def menu():
    while True:
        print("\n" + "=" * 50)
        print("AKILLI GERİ DÖNÜŞÜM VE ATIK YÖNETİMİ")
        print("=" * 50)

        print("1. Vatandaş kaydet")
        print("2. Vatandaşları listele")
        print("3. Atık teslimatı oluştur")
        print("4. Vatandaş puanını sorgula")
        print("5. Ödül kataloğunu listele")
        print("6. Ödül taleplerini listele")
        print("7. Toplama noktalarını listele")
        print("8. Öncelikli toplama noktalarını listele")
        print("9. Personelleri listele")
        print("10. Toplama araçlarını listele")
        print("0. Çıkış")

        secim = input("\nSeçiminiz: ").strip()

        try:
            if secim == "1":
                ad = input("Ad: ").strip()
                soyad = input("Soyad: ").strip()
                eposta = input("E-posta: ").strip()
                telefon = input("Telefon: ").strip()

                if not ad or not soyad:
                    print("Ad ve soyad boş bırakılamaz.")
                    continue

                vatandas_ekle(
                    ad, soyad, eposta or None,
                    telefon or None
                )

            elif secim == "2":
                vatandaslari_listele()

            elif secim == "3":
                vatandas_id = int(input("Vatandaş ID: "))
                nokta_id = int(input("Toplama noktası ID: "))
                atik_turu_id = int(input("Atık türü ID: "))

                miktar = Decimal(
                    input("Atık miktarı (kg): ").replace(",", ".")
                )

                if not miktar.is_finite() or miktar <= 0:
                    print("Geçerli bir miktar giriniz.")
                    continue

                atik_teslim_et(
                    vatandas_id,
                    nokta_id,
                    atik_turu_id,
                    miktar
                )

            elif secim == "4":
                vatandas_id = int(input("Vatandaş ID: "))
                puan = vatandas_puani_getir(vatandas_id)
                print("Kullanılabilir puan:", puan)

            elif secim == "5":
                kayitlari_goster(odulleri_listele())

            elif secim == "6":
                kayitlari_goster(
                    odul_taleplerini_listele()
                )

            elif secim == "7":
                kayitlari_goster(
                    toplama_noktalarini_listele()
                )

            elif secim == "8":
                kayitlari_goster(
                    dolu_noktalari_listele()
                )

            elif secim == "9":
                kayitlari_goster(personelleri_listele())

            elif secim == "10":
                kayitlari_goster(araclari_listele())

            elif secim == "0":
                print("Program kapatılıyor.")
                break

            else:
                print("Geçersiz seçim.")

        except (ValueError, InvalidOperation):
            print("Hatalı veri girişi yaptınız.")

        except Error as hata:
            print("Veritabanı hatası:", hata)


if __name__ == "__main__":
    menu()
