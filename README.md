# Akıllı Geri Dönüşüm ve Atık Yönetimi Sistemi

## 1. Proje Hakkında

Akıllı Geri Dönüşüm ve Atık Yönetimi Sistemi, geri dönüştürülebilir atıkların kayıt altına alınmasını, vatandaşların geri dönüşüme teşvik edilmesini ve atık toplama süreçlerinin yönetilmesini amaçlayan ilişkisel veritabanı tabanlı bir yazılım projesidir.

Proje, Veri Tabanı Yönetimi dersi kapsamında Python ve MySQL teknolojileri kullanılarak geliştirilmiştir.

## 2. Projenin Amaçları

- Vatandaş bilgilerinin merkezi bir veritabanında saklanması.
- Atık teslimatlarının kayıt altına alınması.
- Atık türüne ve miktarına göre puan hesaplanması.
- Puan tabanlı ödül sisteminin oluşturulması.
- Toplama noktalarının doluluk oranlarının takip edilmesi.
- Öncelikli toplama noktalarının belirlenmesi.
- Personel ve toplama araçlarının yönetilmesi.
- SQL sorguları aracılığıyla sistem raporlarının oluşturulması.

## 3. Kullanılan Teknolojiler

| Teknoloji | Kullanım amacı |
|---|---|
| Python | Uygulama geliştirme |
| MySQL | İlişkisel veritabanı yönetimi |
| MySQL Workbench | Veritabanı tasarımı ve sorgulama |
| MySQL Connector/Python | Python ve MySQL bağlantısı |
| SQL | Veri tanımlama, işleme ve raporlama |
| GitHub | Sürüm kontrolü ve proje dokümantasyonu |
| CLI | Terminal tabanlı kullanıcı arayüzü |

## 4. Sistem Mimarisi

Proje modüler yazılım mimarisi kullanılarak geliştirilmiştir.

- **Core:** Veritabanı bağlantı yönetimi.
- **Src:** Vatandaş, atık, ödül ve toplama işlemleri.
- **Doc:** Proje dokümantasyonu, geliştirme günlüğü ve test raporu.
- **CLI:** Kullanıcı menüsü ve işlem yönlendirmeleri.
- **Main:** Uygulamanın başlangıç noktası.

## 5. Veritabanı Tasarımı

Sistem sekiz ilişkisel veritabanı tablosundan oluşmaktadır.

| Tablo | Açıklama |
|---|---|
| Vatandaslar | Vatandaş bilgileri |
| AtikTurleri | Atık türleri ve puan değerleri |
| ToplamaNoktalari | Atık toplama merkezleri |
| AtikTeslimati | Atık teslimat kayıtları |
| OdulKatalogu | Ödüller ve stok bilgileri |
| OdulTalepleri | Vatandaşların ödül talepleri |
| Personeller | Personel bilgileri |
| ToplamaAraclari | Araç bilgileri ve görevlendirmeler |

Tablolar arasında PRIMARY KEY ve FOREIGN KEY ilişkileri kullanılarak veri bütünlüğünün korunması amaçlanmıştır.

### Tablolar Arasındaki İlişkiler

| Ana tablo | İlişkili tablo | İlişki |
|---|---|---|
| Vatandaslar | AtikTeslimati | 1:N |
| AtikTurleri | AtikTeslimati | 1:N |
| ToplamaNoktalari | AtikTeslimati | 1:N |
| Vatandaslar | OdulTalepleri | 1:N |
| OdulKatalogu | OdulTalepleri | 1:N |
| Personeller | ToplamaAraclari | 1:N |
| ToplamaNoktalari | ToplamaAraclari | 1:N |

## 6. Sistem Fonksiyonları

### Vatandaş ve Atık İşlemleri

1. Vatandaş kaydetme
2. Vatandaşları listeleme
3. Atık teslimatı oluşturma
4. Vatandaş puanını sorgulama

### Ödül İşlemleri

5. Ödül kataloğunu listeleme
6. Ödül taleplerini listeleme
7. Ödül talebi oluşturma

### Toplama ve Araç İşlemleri

8. Toplama noktalarını listeleme
9. Öncelikli toplama noktalarını listeleme
10. Personelleri listeleme
11. Toplama araç
