from models.record import Record
from .base_adapter import BaseAdapter


class MevzuatAdapter(BaseAdapter):
    """Ayrıştırılmış kanun verisini (kanun.json) evrensel Record modeline çevirir.

    book = kanun adı, chapter = madde no (geçici maddelerde 0), title = başlık,
    metadata = madde no, bölüm, başlık yolu, değişiklik notları.
    """

    def load(self, json_data, metadata):

        kanun = json_data["kanun"]
        records = []

        for m in json_data["maddeler"]:

            records.append(

                Record(
                    source=metadata.get("source", "mevzuat"),
                    language=metadata.get("language", "tr"),
                    version=metadata.get("version", kanun["kisa"].lower()),
                    book=kanun["ad"],
                    chapter=m["no"] if isinstance(m["no"], int) else 0,
                    verse=0,
                    title=m["baslik"],
                    text=m["metin"],
                    metadata={
                        "madde": m["no"],
                        "bolum": m.get("ust", ""),
                        "yol": m["yol"],
                        "dipnot": m.get("dipnot", []),
                        "kaynak": json_data.get("kaynak", ""),
                        "alinma": json_data.get("alinma", ""),
                    },
                )

            )

        return records
