
USE akilli_geri_donusum;

-- 1. Örnek vatandaşlar

INSERT IGNORE INTO Vatandaslar
(vatandas_id, ad, soyad, eposta, telefon, kayit_tarihi)
VALUES
(1, 'Ahmet', 'Yılmaz', 'ahmet@example.com', '5550000001', CURDATE()),
(2, 'Ayşe', 'Demir', 'ayse@example.com', '5550000002', CURDATE()),
(3, 'Mehmet', 'Kaya', 'mehmet@example.com', '5550000003', CURDATE());


-- 2. Atık türleri

INSERT IGNORE INTO AtikTurleri
(atik_turu_id, tur_adi, puan_degeri, aciklama)
VALUES
(1, 'Plastik', 10, 'Plastik ambalaj atıkları'),
(2, 'Kağıt', 5, 'Kağıt ve karton atıkları'),
(3, 'Cam', 8, 'Cam şişe ve ambalajlar'),
(4, 'Metal', 15, 'Metal atıklar'),
(5, 'Elektronik', 25, 'Elektronik cihaz atıkları');


-- 3. Toplama noktaları

INSERT IGNORE INTO ToplamaNoktalari
(nokta_id, nokta_adi, adres, ilce, kapasite, doluluk_orani, aktif_mi)
VALUES
(1, 'Talas Toplama Merkezi', 'Örnek Talas adresi', 'Talas', 1000, 45, TRUE),
(2, 'Melikgazi Toplama Merkezi', 'Örnek Melikgazi adresi', 'Melikgazi', 1500, 85, TRUE),
(3, 'Kocasinan Toplama Merkezi', 'Örnek Kocasinan adresi', 'Kocasinan', 1200, 92, TRUE);


-- 4. Ödül kataloğu

INSERT IGNORE INTO OdulKatalogu
(odul_id, odul_adi, gerekli_puan, stok_miktari, aciklama, aktif_mi)
VALUES
(1, 'Bez Çanta', 50, 30, 'Yeniden kullanılabilir çanta', TRUE),
(2, 'Matara', 100, 20, 'Çevre dostu matara', TRUE),
(3, 'Fidan', 150, 15, 'Ağaç fidanı', TRUE);


-- 5. Personeller

INSERT IGNORE INTO Personeller
(personel_id, ad, soyad, telefon, eposta, gorev, ise_baslama_tarihi)
VALUES
(1, 'Ali', 'Çelik', '5550000011', 'ali@example.com', 'Sürücü', CURDATE()),
(2, 'Zeynep', 'Arslan', '5550000012', 'zeynep@example.com', 'Saha Görevlisi', CURDATE());


-- 6. Toplama araçları

INSERT IGNORE INTO ToplamaAraclari
(arac_id, plaka, arac_modeli, kapasite, personel_id, nokta_id, aktif_mi)
VALUES
(1, '38 TST 001', 'Ford Transit', 2000, 1, 1, TRUE),
(2, '38 TST 002', 'Fiat Ducato', 1500, NULL, 2, TRUE);


-- 7. Atık teslimatları

INSERT IGNORE INTO AtikTeslimati
(teslimat_id, vatandas_id, nokta_id, atik_turu_id, miktar, kazanilan_puan)
VALUES
(1, 1, 1, 1, 10, 100),
(2, 2, 2, 2, 8, 40),
(3, 3, 3, 4, 5, 75);


-- 8. Ödül talepleri

INSERT IGNORE INTO OdulTalepleri
(talep_id, vatandas_id, odul_id, durum)
VALUES
(1, 1, 1, 'Beklemede');
