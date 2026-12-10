# Veritabanı Yönetimi Projesi – Akıllı Geri Dönüşüm ve Atık Yönetimi Sistemi
Sürdürülebilir atık yönetimi, vatandaş puan teşvik sistemi ve toplama noktaları takibi için geliştirilmiş veri tabanı projesidir
Bu proje, şehir genelindeki geri dönüşüm süreçlerini otomatize etmek, vatandaşların atık teslimatlarını puan tabanlı bir ödül sistemiyle teşvik etmek ve toplama noktalarının doluluk/operasyon durumlarını takip etmek amacıyla tasarlanmış bir veritabanı yönetim sistemidir.

## Projenin Amacı
- Vatandaşların geri dönüşüme katılımını artırmak için puan ve ödül mekanizması sunmak
- Atık türlerine göre puan hesaplamalarını veritabanı seviyesinde hesaplamak
- Toplama noktaları, sahadaki personeller ve araçların takibini sağlamak

## Veritabanı Tabloları
1. **Vatandaslar:** Sisteme kayıtlı kullanıcı bilgileri ve güncel puan bakiyeleri
2. **ToplamaNoktalari:** Şehirdeki konteyner ve toplama merkezlerinin konum ve durum bilgileri
3. **AtikTurleri:** Plastik, cam, kağıt, pil gibi atık kategorileri ve kg/puan katsayıları
4. **AtikTeslimati:** Vatandaşların yaptığı atık teslimatları ve kazanılan puan kayıtları
5. **OdulKatalogu:** Puanlarla alınabilecek hediye/indirim kuponlarının listesi
6. **OdulTalepleri:** Vatandaşların puan harcayarak oluşturduğu ödül siparişleri
7. **Personeller:** Toplama noktalarında görevli saha personel bilgileri
8. **ToplamaAraclari:** Atıkları toplayan araçların ve sorumlu personellerin kaydı
 Kullanılan Teknolojiler

- MySQL
- MySQL Workbench

5. Gerçekleştirilen Çalışmalar

- Veritabanı oluşturdum.
- 8 temel veritabanı tablosu hazırlayıp SQL kodlarını yükledim.
- Tablolar arasında birincil anahtar (Primary Key) yapıları oluşturdum.
- İlgili tablolar arasında yabancı anahtar (Foreign Key) bağlantıları kurdum.
- Veritabanı oluşturma kodları "schema.sql" dosyasına kaydedip yükledim.
- 
Projenin Aşamaları

Projenin devamında aşağıdaki çalışmaların gerçekleştirilmesi planlıyorum.

- Örnek verilerin veritabanına eklenmesi.
- Veri ekleme, silme, güncelleme ve listeleme sorgularının hazırlanması.
- İlişkili tablolar üzerinde JOIN sorgularının oluşturulması.
- Trigger yapılarının geliştirilmesi.
- ER diyagramının hazırlanması.
- Veritabanının test edilmesi.

 Proje Durumu

Projenin veritabanı oluşturma ve temel tablo tasarımı aşaması tamamladım.
## 2. Hafta – 03.12.2026

Bu hafta veritabanı projesinin Python ile geliştirilmesine başladım. Projenin daha düzenli ve geliştirilebilir olması için dosyaları görevlerine göre farklı klasörlere ayırdım.

### Adım 1 – Core Klasörünün Oluşturulması

- `core/database.py` dosyasını oluşturdum.
- Python ile MySQL arasındaki bağlantıyı sağlayacak fonksiyonu hazırladım.
- Veritabanı parolasının kod içerisinde açık şekilde bulunmaması için getpass kullandım.

### Adım 2 – Kütüphane Gereksinimlerinin Belirlenmesi

- `requirements.txt` dosyasını oluşturdum.
- MySQL bağlantısı için gerekli olan mysql-connector-python kütüphanesini tanımladım.

### Adım 3 – Vatandaş İşlemlerinin Hazırlanması

- `src` klasörünü oluşturdum.
- `src/vatandas.py` dosyasını ekledim.
- Yeni vatandaş kaydı oluşturma ve kayıtlı vatandaşları listeleme fonksiyonlarını hazırladım.

### Adım 4 – Atık Teslimatı ve Puan Hesaplama

- `src/atik.py` dosyasını oluşturdum.
- Atık teslimatlarının veritabanına kaydedilmesi için gerekli fonksiyonu hazırladım.
- Atık türüne ve miktarına göre puan hesaplama işlemini ekledim.
- Geçersiz atık miktarları için kontrol mekanizması oluşturdum.

### Adım 5 – Proje Dokümantasyonu

- `doc` klasörünü oluşturdum.
- `gelistirme_gunlugu.md` dosyasına haftalık çalışmaları ve geliştirme aşamalarını ekledim.

### Güncel Proje Durumu

- [x] Veritabanı ve 8 tablonun oluşturulması
- [x] Core klasörünün oluşturulması
- [x] Src klasörünün oluşturulması
- [x] Vatandaş işlemlerinin hazırlanması
- [x] Atık işlemlerinin hazırlanması
- [x] Doc klasörünün oluşturulması
- [ ] Ödül işlemlerinin hazırlanması
- [ ] Toplama noktası işlemlerinin hazırlanması
- [ ] CLI dosyasının oluşturulması
- [ ] Main dosyasının oluşturulması
- [ ] Python ve MySQL bağlantısının test edilmesi
- [ ] Uygulamanın genel çalışma testlerinin yapılması

Python kodlarının hazırlanmasına devam edilmektedir. Hazırlanan fonksiyonların çalışma testleri henüz gerçekleştirilmemiştir.
## 3. Hafta – Proje Geliştirmeleri (10.12.2026)

Bu hafta veritabanı şemasının iyileştirilmesine, Python modüllerinin geliştirilmesine ve sistemin bütünleşik bir yapıya kavuşturulmasına odaklanılmıştır.

### Gerçekleştirilen Çalışmalar

- **schema.sql:** Tekrarlanan tablo tanımı kaldırıldı ve veritabanı şeması düzenlendi.
- **odul.py:** Vatandaş puanlarının hesaplanması, ödül kataloğunun ve ödül taleplerinin listelenmesi için gerekli fonksiyonlar oluşturuldu.
- **toplama.py:** Toplama noktalarının, doluluk oranlarının, personellerin ve araçların listelenmesi için gerekli sorgular hazırlandı.
- **cli.py:** Sistemin temel modüllerini birleştiren terminal tabanlı kullanıcı menüsü oluşturuldu.
- **main.py:** Uygulamanın merkezi başlangıç noktası hazırlandı.
- **gelistirme_gunlugu.md:** Haftalık geliştirme süreci kayıt altına alındı.

### Kullanılan SQL Yapıları

- INNER JOIN
- LEFT JOIN
- SUM
- COALESCE
- WHERE
- ORDER BY
- INSERT INTO
- SELECT

### Sonraki Geliştirme Hedefleri

- MySQL ve Python bağlantısının test edilmesi.
- Örnek verilerin oluşturulması.
- Ödül talebi oluşturma mekanizmasının geliştirilmesi.
- Araç atama ve doluluk güncelleme işlemlerinin eklenmesi.
- Veri bütünlüğü kontrollerinin gerçekleştirilmesi.
- Sistem testleri ve hata düzeltmeleri.
- Projenin teslim sürümünün hazırlanması.

Temel yazılım modülleri oluşturulmuş olup sistemin çalışma testleri henüz tamamlanmamıştır.
