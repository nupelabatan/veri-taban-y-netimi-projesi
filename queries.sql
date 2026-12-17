
USE akilli_geri_donusum;

-- 1. Kayıtlı vatandaşların listelenmesi

SELECT *
FROM Vatandaslar;


-- 2. Vatandaşların toplam atık miktarı ve puanları

SELECT
    v.vatandas_id,
    v.ad,
    v.soyad,
    COALESCE(SUM(a.miktar), 0) AS toplam_atik,
    COALESCE(SUM(a.kazanilan_puan), 0) AS toplam_puan
FROM Vatandaslar v
LEFT JOIN AtikTeslimati a
    ON v.vatandas_id = a.vatandas_id
GROUP BY v.vatandas_id, v.ad, v.soyad
ORDER BY toplam_puan DESC;


-- 3. Atık türlerine göre toplam atık miktarı

SELECT
    t.tur_adi,
    COUNT(a.teslimat_id) AS teslimat_sayisi,
    COALESCE(SUM(a.miktar), 0) AS toplam_miktar
FROM AtikTurleri t
LEFT JOIN AtikTeslimati a
    ON t.atik_turu_id = a.atik_turu_id
GROUP BY t.atik_turu_id, t.tur_adi
ORDER BY toplam_miktar DESC;


-- 4. Öncelikli toplama noktaları

SELECT
    nokta_adi,
    ilce,
    kapasite,
    doluluk_orani
FROM ToplamaNoktalari
WHERE doluluk_orani >= 80
    AND aktif_mi = TRUE
ORDER BY doluluk_orani DESC;


-- 5. İlçelere göre ortalama doluluk oranı

SELECT
    ilce,
    COUNT(*) AS nokta_sayisi,
    ROUND(AVG(doluluk_orani), 2) AS ortalama_doluluk
FROM ToplamaNoktalari
WHERE aktif_mi = TRUE
GROUP BY ilce;


-- 6. Ödül taleplerinin detaylı listesi

SELECT
    t.talep_id,
    v.ad,
    v.soyad,
    o.odul_adi,
    o.gerekli_puan,
    t.talep_tarihi,
    t.durum
FROM OdulTalepleri t
INNER JOIN Vatandaslar v
    ON t.vatandas_id = v.vatandas_id
INNER JOIN OdulKatalogu o
    ON t.odul_id = o.odul_id
ORDER BY t.talep_tarihi DESC;


-- 7. Toplama araçları ve görevli personeller

SELECT
    a.plaka,
    a.arac_modeli,
    CONCAT(p.ad, ' ', p.soyad) AS personel,
    n.nokta_adi
FROM ToplamaAraclari a
LEFT JOIN Personeller p
    ON a.personel_id = p.personel_id
LEFT JOIN ToplamaNoktalari n
    ON a.nokta_id = n.nokta_id
WHERE a.aktif_mi = TRUE;


-- 8. Toplam 50 puan ve üzeri kazanan vatandaşlar

SELECT
    v.vatandas_id,
    v.ad,
    v.soyad,
    SUM(a.kazanilan_puan) AS toplam_puan
FROM Vatandaslar v
INNER JOIN AtikTeslimati a
    ON v.vatandas_id = a.vatandas_id
GROUP BY v.vatandas_id, v.ad, v.soyad
HAVING SUM(a.kazanilan_puan) >= 50
ORDER BY toplam_puan DESC;


-- 9. Hiç atık teslim etmeyen vatandaşlar

SELECT
    v.vatandas_id,
    v.ad,
    v.soyad
FROM Vatandaslar v
WHERE NOT EXISTS (
    SELECT 1
    FROM AtikTeslimati a
    WHERE a.vatandas_id = v.vatandas_id
);


-- 10. Aylık atık teslimat raporu

SELECT
    YEAR(teslimat_tarihi) AS yil,
    MONTH(teslimat_tarihi) AS ay,
    COUNT(*) AS teslimat_sayisi,
    SUM(miktar) AS toplam_atik,
    SUM(kazanilan_puan) AS toplam_puan
FROM AtikTeslimati
GROUP BY
    YEAR(teslimat_tarihi),
    MONTH(teslimat_tarihi)
ORDER BY yil DESC, ay DESC;


-- 11. Ödüllerin talep edilme sayıları

SELECT
    o.odul_adi,
    o.stok_miktari,
    COUNT(t.talep_id) AS talep_sayisi
FROM OdulKatalogu o
LEFT JOIN OdulTalepleri t
    ON o.odul_id = t.odul_id
GROUP BY o.odul_id, o.odul_adi, o.stok_miktari
ORDER BY talep_sayisi DESC;


-- 12. Sistemin genel performans raporu

SELECT
    COUNT(*) AS toplam_teslimat,
    COALESCE(SUM(miktar), 0) AS toplam_atik,
    COALESCE(SUM(kazanilan_puan), 0) AS toplam_puan,
    COALESCE(AVG(miktar), 0) AS ortalama_teslimat,
    COALESCE(MAX(miktar), 0) AS en_yuksek_teslimat,
    COALESCE(MIN(miktar), 0) AS en_dusuk_teslimat
FROM AtikTeslimati;
