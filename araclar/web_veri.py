"""Web arayüzü için kanun verisini paketler: web/veri/dizin.json + web/veri/k/<kod>.json.

Madde kaydı sıkıştırılmış dizi olarak yazılır: [no, ust, yol, metin, dipnotlar].
Kaynak: data/sources/mevzuat/tr/<kod>/kanun.json (mevzuat.gov.tr; FSEK md. 31).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))
from mevzuat.kanunlar import KANUNLAR, KONULAR, veri_yolu  # noqa: E402

HEDEF = ROOT / "web" / "veri"


def main():
    (HEDEF / "k").mkdir(parents=True, exist_ok=True)
    dizin = {"konular": KONULAR, "kanunlar": []}
    toplam = 0
    for kod, k in KANUNLAR.items():
        v = json.loads(veri_yolu(kod).read_text(encoding="utf-8"))
        maddeler = [[m["no"], m["ust"], m["yol"], m["metin"], m["dipnot"]] for m in v["maddeler"]]
        (HEDEF / "k" / f"{kod}.json").write_text(
            json.dumps(maddeler, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        dizin["kanunlar"].append({"kod": kod, **k, "kaynak": v["kaynak"], "alinma": v["alinma"],
                                  "sayi": len(maddeler)})
        toplam += len(maddeler)
    dizin["toplam"] = toplam
    (HEDEF / "dizin.json").write_text(json.dumps(dizin, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(dizin['kanunlar'])} kanun, {toplam} madde → {HEDEF}")


if __name__ == "__main__":
    main()
