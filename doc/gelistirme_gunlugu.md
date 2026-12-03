# Proje Geliştirme Günlüğü

## 1. Hafta – 26.11.2026

- MySQL ve MySQL Workbench kurulumu yaptım
- Akıllı geri dönüşüm sisteminin veritabanı oluşturdum
- Sistemin ihtiyaçlarına uygun 8 tablo hazırladım
- Primary Key ve Foreign Key yapıları oluşturdum
- SQL kodları schema.sql dosyasına kaydettim
- Proje dosyaları GitHub deposuna ekledim

## 2. Hafta – 03.12.2026

### Adım 1: Veritabanı Bağlantısı

Core klasörü oluşturuldum. database.py dosyasında Python ile MySQL arasındaki bağlantıyı sağlayacak fonksiyon hazırlandım.

### Adım 2: Kütüphane Gereksinimleri

Requirements.txt dosyası oluşturularak mysql-connector-python kütüphanesi tanımlandı.

### Adım 3: Vatandaş İşlemleri

Src klasörü oluşturuldu. vatandas.py dosyasında vatandaş ekleme ve listeleme fonksiyonları hazırlandım.

### Adım 4: Atık İşlemleri

Atik.py dosyası oluşturuldu. Atık teslimatlarının kaydedilmesi ve teslim edilen atık miktarına göre puan hesaplanması için gerekli fonksiyon hazırlandım.

### Adım 5: Dokümantasyon

Doc klasörü oluşturularak projenin haftalık geliştirme aşamaları kaydettim.

## Test Durumu

Veritabanı tabloları MySQL Workbench üzerinde oluşturulmuştur. Python fonksiyonlarının bağlantı ve çalışma testleri henüz gerçekleştirilmemiştir.
