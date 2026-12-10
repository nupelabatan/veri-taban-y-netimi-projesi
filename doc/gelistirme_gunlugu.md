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
## 3. Hafta – 10.12.2026

### Adım 1 – Veritabanı Şemasının Düzenlenmesi

`schema.sql` dosyası incelendi. Tekrarlanan tablo tanımı kaldırıldı ve SQL dosyasının yeniden çalıştırılabilmesi için IF NOT EXISTS ifadeleri eklendi. Mevcut tablo ilişkileri korundu.

### Adım 2 – Ödül Yönetimi Modülü

`odul.py` dosyası oluşturuldu. Vatandaşların kullanılabilir puanlarının hesaplanması, ödül kataloğunun ve ödül taleplerinin listelenmesi için SQL sorguları hazırlandı.

### Adım 3 – Atık Toplama Yönetimi Modülü

`toplama.py` dosyası oluşturuldu. Toplama noktalarının doluluk oranlarının, personellerin ve toplama araçlarının listelenmesi için gerekli fonksiyonlar hazırlandı. Doluluk oranı %80 ve üzerindeki noktaların belirlenmesine yönelik sorgu eklendi.

### Adım 4 – Terminal Kullanıcı Arayüzü

`cli.py` dosyası oluşturuldu. Vatandaş, atık teslimatı, ödül ve toplama yönetimi modülleri ortak bir kullanıcı menüsünde birleştirildi. Temel veri girişi ve hata kontrol mekanizmaları eklendi.

### Adım 5 – Ana Program

`main.py` dosyası oluşturuldu. Uygulamanın merkezi başlangıç noktası hazırlandı ve terminal kullanıcı menüsü ana programa bağlandı.

### Mevcut Durum

Veritabanı şeması düzenlendi ve temel Python modüllerinin entegrasyonu gerçekleştirildi. MySQL bağlantı testleri, örnek veri girişleri, ödül talebi oluşturma, araç atama ve sistemin çalışma testleri sonraki aşamalarda gerçekleştirilecektir.
