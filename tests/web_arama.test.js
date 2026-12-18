// Web arama mantığı testi: node tests/web_arama.test.js
const fs = require("fs"), path = require("path");
const WEB = path.join(__dirname, "..", "web");
global.window = global;
global.fetch = async (u) => ({ json: async () => JSON.parse(fs.readFileSync(path.join(WEB, u), "utf8")) });
for (const f of ["dil.js", "arama.js", "rehber.js"]) eval(fs.readFileSync(path.join(WEB, "js", f), "utf8"));

const BEKLENEN = [ // [soru, ilk sonuçta beklenen kanun, (isteğe bağlı) madde]
  ["tck 141", "tck", 141], ["anayasa 10", "anayasa", 10], ["TMK md 166", "tmk", 166],
  ["6284 sayılı kanun 5. madde", "aile", 5], ["md 344", "tbk", 344], ["iik 3/a", "iik", "3/a"],
  ["iş kanunu geçici 1", "isk", "Geçici 1"],
  ["kiracı 10 yıl dolunca çıkarılabilir mi", "tbk", 347],
  ["ev sahibi kirayı ne kadar artırabilir", "tbk", 344],
  ["boşanma sebepleri nelerdir", "tmk", 161],
  ["nafaka ne zaman bağlanır", "tmk", 175],
  ["babam vefat etti miras kime kalır", "tmk", 495],
  ["işten çıkarıldım haklarım ne", "isk", 17],
  ["maaşım iki aydır yatmadı", "isk", 34],
  ["yıllık izin kaç gün", "isk", 53],
  ["internetten aldığım ürünü iade etmek istiyorum", "tkhk", 48],
  ["aldığım telefon bozuk çıktı", "tkhk", 8],
  ["arabam çalındı", "tck", 141],
  ["dolandırıldım ne yapmalıyım", "tck", 157],
  ["komşum gece gürültü yapıyor", "kmk", 18],
  ["apartman aidatını ödemeyen komşu", "kmk", 20],
  ["alkollü araç kullanmanın cezası", "trafik", 48],
  ["trafik cezasına itiraz", "kabahat", 27],
  ["ödeme emrine itiraz süresi", "iik", 62],
  ["maaşıma haciz geldi", "iik", 83],
  ["kişisel verilerimi silmesini istiyorum", "kvkk", 11],
  ["bana hakaret etti", "tck", 125],
  ["eşim beni dövüyor", "aile", 1],
  // serbest arama (kart yok): konu yönlendirmesi doğru kanunu öne almalı
  ["şirket kurmak için kaç ortak gerekir", "ttk"],
  ["markamı tescil ettirmek istiyorum", "smk"],
  ["memur disiplin cezası", "dmk"],
  ["ehliyetime el konuldu", "trafik"],
  ["kaçak yapı yıkım kararı", "imar"],
  ["yurt dışı borçlanma nasıl yapılır", "yurtdisi"],
  ["tapuda hisseli arsa satışı", "tmk"],
];
(async () => {
  const dizin = JSON.parse(fs.readFileSync(path.join(WEB, "veri/dizin.json"), "utf8"));
  const t0 = Date.now();
  await Arama.yukle(dizin);
  console.log(`dizin: ${Arama.sayi} madde, ${Date.now() - t0} ms`);
  let ok = 0;
  for (const [soru, kod, no] of BEKLENEN) {
    const c = Rehber.cevapla(soru, "tbk");
    const ilk = c.maddeler[0];
    const dogru = ilk && ilk.kod === kod && (no === undefined || String(ilk.no) === String(no));
    if (dogru) ok++;
    console.log(`${dogru ? "✓" : "✗"} ${soru} → ${c.tur}: ${c.maddeler.slice(0, 3).map((m) => m.kod + " " + m.no).join(", ")}`);
  }
  console.log(`Sorular: ${ok}/${BEKLENEN.length}`);
  process.exit(ok === BEKLENEN.length ? 0 : 1);
})();
