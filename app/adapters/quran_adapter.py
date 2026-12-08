from models.record import Record
from .base_adapter import BaseAdapter


class QuranAdapter(BaseAdapter):

    def load(self, json_data, metadata):

        records = []

        for verse in json_data["verses"]:

            records.append(

                Record(

                    source=metadata["source"],

                    language=metadata["language"],

                    version=metadata["version"],

                    book=metadata["book"],

                    chapter=metadata["chapter"],

                    verse=verse["verseNumber"],

                    text=verse["turkish"]["diyanet_vakfi"],

                    original_text=verse["arabic"]

                )

            )

        return records