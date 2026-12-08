"""Soruyu cevaba çeviren kurallar: konu kartları, kapsam dışı yönlendirme, başvuru yerleri.

Sıra: konu kartı (sık sorulan durum → doğrudan madde) → kapsam dışı (başka kanun → ilgili makam) → arama.
"""

from .dil import gecer, tr_lower

# Konuya göre başvuru yeri (cevabın altına yazılır)
YONLENDIRME = [
    (("kira", "kirac", "kiraya", "tahliy", "ev sahib"),
     "Kira uyuşmazlıklarında dava öncesi arabuluculuk zorunlu: adliyedeki arabuluculuk bürosu."),
    (("tüket", "ayıpl", "iade", "garant"), "Tüketici Hakem Heyeti / e-Devlet Tüketici Bilgi Sistemi (TÜBİS)."),
    (("işçi", "kıdem", "ihbar", "maaş", "işver", "işten"), "İş uyuşmazlıklarında zorunlu arabuluculuk; ALO 170."),
    (("vergi", "kdv", "beyan"), "GİB / VİMER 189."),
]
GENEL_YONLENDIRME = "Somut durum için baroların adli yardım bürosu veya bir avukat."

# Henüz eklenmemiş kanunların konuları: doğrudan ilgili kanun ve makam
KAPSAM_DISI = [  # (anahtar ifadeler, düzenleyen kanun, başvuru yeri)
    (("boşan", "velay", "nafak", "evlen", "nişan", "soyad"), "Türk Medeni Kanunu (aile hukuku)",
     "Aile mahkemesi; baroların adli yardım bürosu"),
    (("internet", "online", "cayma", "mesafeli", "sipariş", "kargo"), "Tüketicinin Korunması Hakkında Kanun (6502)",
     "Tüketici Hakem Heyeti / e-Devlet Tüketici Bilgi Sistemi (TÜBİS); ALO 175"),
    (("kredi kart", "kredi borc", "kredi borç", "banka borc", "bankaya borç"),
     "Banka Kartları ve Kredi Kartları Kanunu (5464) ile Tüketicinin Korunması Hakkında Kanun (6502)",
     "Önce bankayla yapılandırma görüşmesi; uyuşmazlıkta Tüketici Hakem Heyeti veya Türkiye Bankalar Birliği "
     "Müşteri Şikâyetleri Hakem Heyeti; icra takibi başladıysa avukat / adli yardım bürosu"),
    (("senet", "çek ", "çeki", "icra", "haciz", "hacz"), "İcra ve İflas Kanunu ile Türk Ticaret Kanunu (kambiyo senetleri)",
     "İcra dairesi; itiraz süreleri kısa olduğu için vakit kaybetmeden bir avukat veya baroların adli yardım bürosu"),
    (("miras", "vasiy", "mirasç", "veras", "tapu", "babamdan", "annemden",
      "dedemden", "rahmetli", "kalan ev", "kalan arsa", "kalan mal", "kalan tarla"),
     "Türk Medeni Kanunu (miras ve eşya hukuku)",
     "Sulh hukuk mahkemesi / noter; tapu işleri için Tapu Müdürlüğü"),
    (("vergi", "beyan", "kdv", "stopa", "fatur"), "Vergi Usul, Gelir Vergisi ve KDV kanunları",
     "Gelir İdaresi Başkanlığı — VİMER 189, gib.gov.tr"),
    (("kıdem", "sgk", "prim", "emekl", "işe iade"), "İş Kanunu (4857) ve SGK mevzuatı",
     "ALO 170; işe iade ve alacak için zorunlu arabuluculuk"),
    (("şirke", "limit", "anoni", "sicil"), "Türk Ticaret Kanunu (6102)",
     "Ticaret Sicil Müdürlüğü / Ticaret Odası"),
    (("ehliy", "trafi", "plaka", "ruhsa"), "Karayolları Trafik Kanunu",
     "e-Devlet; Emniyet Genel Müdürlüğü; kaza tazminatı için sigorta şirketi / Sigorta Tahkim Komisyonu"),
    (("komşu", "gürül", "apart", "aidat", "yöneti"), "Kat Mülkiyeti Kanunu",
     "Apartman yönetimi; sulh hukuk mahkemesi"),
    (("suç", "polis", "savcı", "dolan", "hırsı", "şikay"), "Türk Ceza Kanunu",
     "Cumhuriyet Başsavcılığı (suç duyurusu); acil durumda 112"),
]

# Sık sorulan durumlar → doğrudan TBK maddeleri.
# Her kart: (koşullar, maddeler, not). Koşullar: her gruptan en az bir ifade soruda geçmeli.
KONU_KARTLARI = [
    ([("kira", "ev", "daire", "kiracı"), ("bitmeden", "erken", "dolmadan", "önce"), ("çık", "bırak", "taşın", "boşalt")],
     [325, 347], None),
    ([("ev sahibi", "kiraya veren", "mal sahibi"), ("gir", "gez", "göster", "anahtar")], [319], None),
    ([("kira",), ("art", "zam", "yüksel", "tüfe", "enflasyon")], [344, 345],
     "Kira artışı, bir önceki kira yılının TÜFE on iki aylık ortalama değişimini geçemez; beş yılı dolduran "
     "sözleşmelerde kira hâkim tarafından emsallere göre yeniden belirlenebilir."),
    ([("kombi", "tesisat", "petek", "rutubet", "sızdır", "akıt", "çatı")], [305, 306, 365], None),
    ([("ev", "daire", "kira"), ("bozul", "arıza", "çalışmı")], [305, 306, 365], None),
    ([("maaş", "ücret"), ("geç", "ödenmi", "ödemi", "yatmadı", "yatmıyor", "alamadım", "vermiyor")], [406],
     "İş Kanunu'na tabi işçiler için: ücreti ödeme gününden itibaren 20 gün içinde ödenmeyen işçi iş görmekten "
     "kaçınabilir (İş Kanunu md. 34)."),
    ([("yıllık izin", "senelik izin", "izin hakkı"), ("kaç", "süre", "ne kadar", "gün")], [422, 423, 424],
     "İş Kanunu'na tabi işçilerde süreler daha uzundur: 1–5 yıl kıdemde 14 gün, 5–15 yılda 20 gün, "
     "15 yıl ve üzerinde 26 gün (İş Kanunu md. 53)."),
    ([("kira", "kiracı"), ("ödemi", "ödenmi", "vermiyor", "yatırmı", "yatmı")], [315, 352],
     "Kira alacağı için icra dairesi üzerinden ödeme emriyle tahliye takibi de başlatılabilir (İcra ve İflas Kanunu)."),
    ([("borç", "borc", "ödünç", "para"), ("verdi", "verdiğ", "verdig")], [386, 392],
     "Senet olmasa da alacak geçerlidir; ancak belirli tutarın üzerindeki alacaklar mahkemede yazılı delille "
     "ispatlanır (Hukuk Muhakemeleri Kanunu md. 200). Banka dekontu ve yazışmalar delil olarak kullanılabilir."),
    ([("usta", "tamirci", "müteahhit", "yüklenici", "tadilat", "boyacı", "tesisatçı")], [473, 475, 470], None),
    ([("kefil", "kefal"), ("ödemez", "ödemiyor", "ödemedi", "ne olur", "sorumlu", "başvur", "takip")], [585, 586, 581],
     "Adi kefilde alacaklı önce borçluya başvurmak zorundadır; müteselsil kefilde ise doğrudan kefile gidebilir."),
    ([("ceza",), ("fahiş", "indir", "yüksek", "aşırı", "fazla")], [182], None),
    ([("hafta sonu", "haftasonu", "hafta tatili", "pazar")], [421],
     "İş Kanunu'na tabi işçilere yedi günlük dönem içinde kesintisiz en az 24 saat hafta tatili verilir "
     "(İş Kanunu md. 46)."),
    ([("ev sahibi", "evin sahibi", "kiraya veren", "mal sahibi"), ("vefat", "öldü", "ölmüş", "rahmetli", "ölürse")],
     [310], "Ev sahibinin ölümüyle kira sözleşmesi kendiliğinden sona ermez; mirasçıları sözleşmenin tarafı olur."),
]


def kapsam_disi(soru):
    s = tr_lower(soru)
    for ifadeler, kanun, makam in KAPSAM_DISI:
        if any(gecer(k, s) for k in ifadeler):
            return kanun, makam
    return None


def konu_karti(soru):
    s = tr_lower(soru)
    for kosullar, nolar, notu in KONU_KARTLARI:
        if all(any(gecer(ifade, s) for ifade in grup) for grup in kosullar):
            return nolar, notu
    return None


def bul(arama, soru):
    """(maddeler, kapsam_dışı, not) döner. kapsam_dışı = (kanun, başvuru yeri) ya da None."""
    kart = konu_karti(soru)
    if kart:
        nolar, notu = kart
        return [m for m in (arama.madde(n) for n in nolar) if m], None, notu
    disari = kapsam_disi(soru)
    if disari:
        return [], disari, None
    return arama.ara(soru, 3), None, None


def yonlendir(soru):
    s = tr_lower(soru)
    for anahtarlar, yer in YONLENDIRME:
        if any(a in s for a in anahtarlar):
            return yer
    return GENEL_YONLENDIRME
