import json


class JsonReader:

    def read(self, filename):

        with open(filename, encoding="utf-8") as f:

            return json.load(f)