# Universal Research Platform

Farklı kaynakları (kanunlar, kutsal kitaplar, şirket belgeleri…) tek bir arama motoru üzerinden incelemek için
modüler bir platform. Her kaynak bir **adapter** ile ortak `Record` modeline çevrilir.

Bir Mr. Anduv! yapımıdır.

## Mevzuat Rehberi

Platformun ilk tamamlanan modülü. Gündelik dille sorulan bir soruya ilgili kanun maddesini numarası, başlık yolu ve
tam metniyle gösterir; konu henüz eklenmemiş bir kanundaysa ilgili kanunu ve başvurulacak makamı söyler.

- **Kapsam:** 45 kanun, 9.282 madde: Anayasa, Türk Medeni, Borçlar, Ceza, Ticaret, İş, Tüketici, İcra ve İflas,
  Kat Mülkiyeti, Karayolları Trafik, KVKK, vergi kanunları ve daha fazlası (liste: `app/mevzuat/kanunlar.py`).
  Uçbirim sürümü şimdilik Türk Borçlar Kanunu ile çalışır; web arayüzü hepsini kapsar.
- **Tamamen çevrimdışı ve ücretsiz:** API, anahtar, internet ya da ek paket gerekmez.
- **Kaynak:** Metin mevzuat.gov.tr'den alınır; her cevapta metnin alındığı tarih yazar. Kanun metinleri
  FSEK md. 31 gereği serbestçe kullanılabilir.
- Bilgilendirme amaçlıdır, hukuki danışmanlık değildir.

### Web arayüzü (`web/`)

Yaşam Rehberi görünüşünde, telefona uygun, internetsiz çalışan arayüz: soru sor, kanunlara göz at, maddeleri kaydet.
Her açılışta dil sorulur (Türkçe / English). Veri `python3 araclar/web_veri.py` ile `web/veri/` altına paketlenir;
arama testleri `node tests/web_arama.test.js`. Yerelde denemek için: `cd web && python3 -m http.server`.

### Kullanım

```bash
python3 app/main.py                 # dil → kaynak menüsü (mevzuat / kuran)
python3 app/mevzuat_rehberi.py      # doğrudan Mevzuat Rehberi
```

Rehberde:

| Yazılan | Sonuç |
|---|---|
| `kiracı 10 yıl dolunca çıkarılabilir mi` | İlgili maddeler + başvuru yeri |
| `md 344` / `347. madde` / `md geçici 1` | Maddenin tam metni, değişiklik notları, önceki/sonraki madde |
| `fihrist` | Kanunun bölümleri ve madde aralıkları |
| `q` | Çıkış |

### Nasıl cevap veriyor

1. **Konu kartı:** Sık sorulan durumlar doğrudan doğru maddeye bağlıdır (erken çıkış → md. 325, kombi arızası → md. 305–306…).
2. **Kapsam dışı:** Boşanma, miras, vergi, kıdem, tüketici, icra gibi konular ilgili kanuna ve makama yönlendirilir.
3. **Arama:** Diğer sorular BM25 ile aranır; gündelik kelimeler kanun terimlerine çevrilir (depozito → güvence, tehdit → korkutma…).

### Test

```bash
python3 tests/test_mevzuat.py       # -v ile her soru
```

Ayrıştırma bütünlüğü, 48 gerçek soru (iki deneme turundan), Türkçe/İngilizce tam akış ve adapter kontrol edilir.
GitHub'da her gönderimde kendiliğinden çalışır.

### Kanunu güncellemek ya da yeni kanun eklemek

```bash
pip install pdfplumber
python3 app/mevzuat_rehberi.py --guncelle tbk
```

Yeni kanun için `app/mevzuat/kanunlar.py` dosyasına bir satır eklenir, sonra aynı komut o kanunun koduyla çalıştırılır.
Veri `data/sources/mevzuat/tr/<kod>/kanun.json` olarak kaydedilir.

## Yapı

```
app/
  main.py                 dil ve kaynak menüsü
  mevzuat_rehberi.py      Mevzuat Rehberi başlatıcısı
  mevzuat/                hukuk modülü: ayrıştırma, dil işleme, arama, rehber kuralları, arayüz
  adapters/               kaynak → Record (kuran, mevzuat)
  models/record.py        evrensel veri modeli
  core/, ai/, ui/, config/  ilk deneme olan Kur'an araştırma akışı
data/sources/
  mevzuat/tr/tbk/         ayrıştırılmış Türk Borçlar Kanunu
  kuran/, incil/          ilk denemeden kalan veriler
tests/test_mevzuat.py
```

## Kur'an akışı (ilk deneme)

`python3 app/main.py` → `kuran`. Cevap yazımı için bilgisayarda yerel yapay zekâ (Ollama) ve `requests` paketi gerekir.
Bu akıştaki meal ve ses verileri lisansı belirsiz bir kaynaktan alındığı için mağaza uygulamalarında kullanılmaz;
Yaşam Rehberi yalnız izinli kaynaklarla geliştirilir. İncil klasörü henüz metin içermez.
