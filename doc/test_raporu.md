# Akıllı Geri Dönüşüm ve Atık Yönetimi Sistemi – Test Raporu

## 1. Test Bilgileri

- Test tarihi: 17.12.2026
- İşletim sistemi: Windows
- Programlama dili: Python 3.14
- Veritabanı: MySQL
- Veritabanı yönetim aracı: MySQL Workbench
- Bağlantı kütüphanesi: mysql-connector-python 26.10.0

## 2. Gerçekleştirilen Testler

| Test | Sonuç |
|---|---|
| MySQL bağlantısı | Başarılı |
| Veritabanı kurulumu | Başarılı |
| 8 tablonun oluşturulması | Başarılı |
| 22 örnek kaydın yüklenmesi | Başarılı |
| Tablo kayıt sayılarının doğrulanması | Başarılı |
| SQL raporlama dosyasının çalıştırılması | Başarılı |
| Genel performans sorgusu | Başarılı |
| Python kütüphanesinin kurulması | Başarılı |
| Ana programın başlatılması | Başarılı |
| Kullanıcı menüsünün görüntülenmesi | Başarılı |
| Python–MySQL bağlantısı | Başarılı |
| Vatandaşların listelenmesi | Başarılı |

## 3. Veritabanı Test Sonuçları

| Tablo | Beklenen kayıt | Gerçekleşen kayıt |
|---|---:|---:|
| Vatandaslar | 3 | 3 |
| AtikTurleri | 5 | 5 |
| ToplamaNoktalari | 3 | 3 |
| AtikTeslimati | 3 | 3 |
| OdulKatalogu | 3 | 3 |
| OdulTalepleri | 1 | 1 |
| Personeller | 2 | 2 |
| ToplamaAraclari | 2 | 2 |
| Toplam | 22 | 22 |

## 4. SQL Performans Raporu

| Ölçüm | Beklenen | Gerçekleşen |
|---|---:|---:|
| Toplam teslimat | 3 | 3 |
| Toplam atık miktarı | 23 kg | 23 kg |
| Toplam kazanılan puan | 215 | 215 |
| Ortalama teslimat | 7,67 kg | 7,67 kg |
| En yüksek teslimat | 10 kg | 10 kg |
| En düşük teslimat | 5 kg | 5 kg |

## 5. Python Uygulaması Testi

Ana program başarıyla başlatılmış ve 13 işlemden oluşan terminal kullanıcı menüsü görüntülenmiştir. MySQL bağlantısı sağlanarak veritabanında bulunan üç örnek vatandaş kaydı uygulama üzerinden listelenmiştir.

## 6. Test Kapsamı ve Sonuç

Gerçekleştirilen temel kurulum, bağlantı, veri yükleme ve sorgulama testleri başarılı sonuçlanmıştır. Kullanıcı menüsündeki diğer fonksiyonların tamamı ayrı ayrı çalışma testine tabi tutulmamıştır.

Sistemin temel veritabanı bağlantısı ve uygulamanın başlatılabilirliği doğrulanmıştır.
