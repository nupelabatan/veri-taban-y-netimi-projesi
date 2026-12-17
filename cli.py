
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
    odul_taleplerini_listele,
    odul_talep_et
)

from src.toplama import (
    toplama_noktalarini_listele,
    dolu_noktalari_listele,
    personelleri_listele,
    araclari_listele,
    arac_ata,
    doluluk_guncelle
)


def kayitlari_goster(kayitlar):
    if not kayitlar:
        print("Kayıt bulunamadı.")
        return

    for kayit in kayitlar:
        print(" | ".join(str(deger) for deger in kayit))


def menu():
    while True:
        print("\n" + "=" * 55)
        print("AKILLI GERİ DÖNÜŞÜM VE ATIK YÖNETİMİ")
        print("=" * 55)

        print("\n--- VATANDAŞ VE ATIK İŞLEMLERİ ---")
        print("1. Vatandaş kaydet")
        print("2. Vatandaşları listele")
        print("3. Atık teslimatı oluştur")
        print("4. Vatandaş puanını sorgula")

        print("\n--- ÖDÜL İŞLEMLERİ ---")
        print("5. Ödül kataloğunu listele")
        print("6. Ödül taleplerini listele")
        print("7. Ödül talebi oluştur")

        print("\n--- TOPLAMA VE ARAÇ İŞLEMLERİ ---")
        print("8. Toplama noktalarını listele")
        print("9. Öncelikli toplama noktalarını listele")
        print("10. Personelleri listele")
        print("11. Toplama araçlarını listele")
        print("12. Araç ataması yap")
        print("13. Doluluk oranını güncelle")

        print("\n0. Çıkış")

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
                    ad, soyad,
                    eposta or None,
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
                kayitlari_goster(odulleri_listele())

                vatandas_id = int(input("Vatandaş ID: "))
                odul_id = int(input("Ödül ID: "))

                odul_talep_et(vatandas_id, odul_id)

            elif secim == "8":
                kayitlari_goster(
                    toplama_noktalarini_listele()
                )

            elif secim == "9":
                kayitlari_goster(
                    dolu_noktalari_listele()
                )

            elif secim == "10":
                kayitlari_goster(personelleri_listele())

            elif secim == "11":
                kayitlari_goster(araclari_listele())

            elif secim == "12":
                arac_id = int(input("Araç ID: "))
                personel_id = int(input("Personel ID: "))
                nokta_id = int(input("Toplama noktası ID: "))

                arac_ata(arac_id, personel_id, nokta_id)

            elif secim == "13":
                nokta_id = int(input("Toplama noktası ID: "))

                doluluk = Decimal(
                    input("Yeni doluluk oranı (%): ").replace(",", ".")
                )

                if not doluluk.is_finite() or not 0 <= doluluk <= 100:
                    print("Doluluk oranı 0 ile 100 arasında olmalıdır.")
                    continue

                doluluk_guncelle(nokta_id, doluluk)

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
