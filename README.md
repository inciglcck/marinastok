<<<<<<< HEAD
Mevsimsel dalgalanmalara ve düzensiz talep yapısına sahip denizcilik yedek parça verileri üzerinde ABC-XYZ sınıflandırması, emniyet stoğu, ROP, EOQ ve 12 aylık geriye dönük politika simülasyonu gibi karar destek algoritmalarını arayüzden bağımsız, okunaklı ve birim testleriyle doğrulanabilir bir servis katmanında kurgulamak; yüksek hacimli stok hareketleri ve CSV veri işlemlerini esnek biçimde yönetmek ve harici bir sunucu kurulumuna ihtiyaç duymadan verileri tek bir taşınabilir dosyada kalıcı olarak saklamak amacıyla Python ve SQLite teknolojileri tercih ettim.
=======
# MarinaStok — Yat Yedek Parça Mağazası için Stok Yenileme Karar Destek Sistemi

**Ders:** BSM2501 Tedarik Zinciri ve Lojistik (2026-2027 Güz Yarıyılı)  
**Proje Kodu:** B01 - MarinaStok  
**Geliştirici:** İnci  

---

## 1. Proje Amacı
Göcek'te yat ve teknelere yedek parça satan **Mavi Pruva Denizcilik** mağazasının mevsimsel (Mayıs–Eylül yoğunluklu) ve farklı tedarik sürelerine sahip ürünleri için stok hareketlerini kayıt altına almak; ABC-XYZ sınıflandırması, emniyet stoğu (SS), yeniden sipariş noktası (ROP) ve ekonomik sipariş miktarı (EOQ) hesaplayarak günlük satın alma önerileri sunan bir karar destek sistemi geliştirmektir.

---

## 2. Kullanılan Teknolojiler ve Seçim Gerekçesi
- **Uygulama Türü:** Masaüstü / Yerel Web Arayüzü (Python tabanlı)
- **Programlama Dili:** Python 3.14
- **Veritabanı:** SQLite (`marinastok.db`)
- **Seçim Gerekçesi:** Mağaza içi kullanımda harici sunucu kurulumu gerektirmeden hızlı, taşınabilir ve kalıcı ilişkisel veri saklama imkânı sunduğu için Python ve SQLite tercih edilmiştir.

---

## 3. Kurulum ve Çalıştırma
*(2. haftada uygulama iskeleti eklendiğinde güncel çalıştırma komutları buraya eklenecektir.)*

1. Depoyu bilgisayarınıza klonlayın veya indirin.
2. Python 3.x ortamında gerekli bağımlılıkları kurun.
3. Uygulama giriş dosyasını çalıştırın.

---

## 4. Kullanıcı Rolleri ve Demo Giriş Bilgileri
- **Mağaza Yöneticisi:** Parametreleri (taşıma maliyeti oranı, hizmet seviyeleri, ABC-XYZ eşikleri) düzenler, analizleri çalıştırır, satın alma sipariş önerilerini onaylar ve raporları inceler.
- **Mağaza / Depo Personeli:** Satış çıkışı, mal kabul girişi ve sayım düzeltmesi kayıtlarını girer, mevcut stok durumunu görüntüler (parametre değiştiremez ve sipariş onaylayamaz).
- *(Demo kullanıcı adı ve şifre bilgileri 2. haftada giriş modülüyle birlikte eklenecektir.)*

---

## 5. Temel Fonksiyonlar
- **Ürün ve Tedarikçi Yönetimi:** Ürün, kategori ve tedarikçi ekleme, düzenleme, pasife alma ve CSV ile toplu yükleme.
- **Stok Hareketleri Kaydı:** Satış çıkışı (stok yetersizse karşılanamayan talebi ayrı kaydetme), mal kabul girişi ve sayım düzeltmesi.
- **Otomatik Stok Durumu Takibi:** Hareket kayıtlarından anlık stok pozisyonunu hesaplama ve ROP seviyesine göre renk kodlu uyarı (Kırmızı / Sarı / Yeşil) gösterme.
- **ABC-XYZ Sınıflandırma Modülü:** Ürünleri ciro katkısına ve talep düzenliliğine göre $3 \times 3$ matriste gruplama.
- **Yenileme Önerisi ve Sipariş Yönetimi:** ROP altına düşen ürünler için sipariş miktarı önerme, satın alma siparişi oluşturma ve teslimatta gerçekleşen tedarik süresini ölçme.
- **Geriye Dönük Simülasyon ve Raporlama:** 12 aylık geçmiş veri üzerinde mevcut durum ile sistem politikasını karşılaştırma ve raporları CSV olarak dışa aktarma.

---

## 6. Kullanılan Lojistik Kavramlar ve Sistem Hesaplamaları
- **ABC Stok Analizi:** Her ürünün yıllık tüketim değeri (`Yıllık Satış Miktarı × Birim Maliyet`) hesaplanır ve toplam tüketim değeri içindeki kümülatif payına göre sınıflandırılır:
  - **A Sınıfı:** Kümülatif pay `≤ %80` (en yüksek ciro katkısı)
  - **B Sınıfı:** Kümülatif pay `%80 – %95` arası
  - **C Sınıfı:** Kümülatif pay `> %95`
- **XYZ Analizi:** Son 12 aylık talebin değişkenlik katsayısı (`CV = Talep Standart Sapması / Ortalama Talep`) hesaplanarak talep düzenliliği belirlenir:
  - **X Sınıfı:** `CV < 0,5` (düzenli ve öngörülebilir talep)
  - **Y Sınıfı:** `0,5 ≤ CV ≤ 1,0` (orta düzey dalgalı talep)
  - **Z Sınıfı:** `CV > 1,0` (düzensiz ve kesintili talep)
- **Emniyet Stoğu (SS):** Hem günlük talepteki hem de tedarik süresindeki belirsizliğe karşı tutulan tampon stoktur. Hizmet seviyesi (`z` değeri) ürünün bulunduğu ABC-XYZ hücresinden alınır:
  - `SS = z × √( (Ortalama Tedarik Süresi × Günlük Talep Varyansı) + (Günlük Ortalama Talep² × Tedarik Süresi Varyansı) )`
  - *(Not: Tedarikçiye ait 3'ten az teslimat kaydı varsa tedarik süresi belirsizliği sıfır alınır ve ekranda uyarı gösterilir.)*
- **Yeniden Sipariş Noktası (ROP):** Eldeki ve yoldaki stok toplamı (`Stok Pozisyonu`) bu eşiğin altına düştüğünde sipariş önerisi tetiklenir:
  - `ROP = (Günlük Ortalama Talep × Ortalama Tedarik Süresi) + Emniyet Stoğu`
- **Ekonomik Sipariş Miktarı (EOQ):** Yıllık sipariş maliyeti ile stok taşıma maliyetini dengeleyen en uygun sipariş miktarıdır. Sonuç tedarikçinin minimum sipariş miktarının altındaysa minimum miktara, paket katı varsa bir üst kata yuvarlanır:
  - `EOQ = √( (2 × Yıllık Talep × Sipariş Başına Maliyet) / Birim Yıllık Taşıma Maliyeti )`
- **Tedarik Süresi (Lead Time):** Satın alma siparişlerindeki `Teslim Tarihi - Sipariş Tarihi` farklarından hesaplanan gerçekleşen ortalama teslim süresi ve standart sapmasıdır.
- **Stoksuz Kalma (Stockout) ve Hizmet Seviyesi:** Sıfır stoklu gün sayısı ile karşılanamayan talep kayıtlarından hesaplanan talep karşılama oranıdır (`Karşılanan Talep / Toplam Talep`).
- **Stok Devir Hızı (Inventory Turnover):** Stokların yıl içinde kaç kez yenilendiğini gösterir (`Satılan Malın Maliyeti / Ortalama Stok Değeri`).

---

## 7. Yapay Zekâ Kullanım Beyanı
Bu projenin 1. hafta analiz ve tasarım aşamasında proje yönergesinin yapılandırılması, depo klasör iskeletinin oluşturulması, ER veri modeli varlıklarının netleştirilmesi ve dokümantasyon taslaklarının düzenlenmesi amacıyla üretken yapay zekâ (Gemini) aracından yararlanılmıştır. Tüm lojistik kavram seçimleri, sistem kuralları ve tasarım kararları ders notları doğrultusunda kontrol edilerek doğrulanmıştır.
>>>>>>> d427c8d (MarinaStok proje dosyaları eklendi)
