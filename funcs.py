import json

class JsonSınıfı():
    @staticmethod
    def json_oku(dosya) ->dict:
        with open(dosya, "r", encoding="utf-8") as d:
            return json.load(d)
        
    @staticmethod
    def json_yaz(dosya, veri) ->None:
        with open(dosya, "w", encoding="utf-8") as d:
            json.dump(veri, d, indent=4, ensure_ascii=False)

class _AbsoluteSolver():
    def __init__(self):
        self.kategoriler = JsonSınıfı.json_oku("data/kategoriler.json")
        self.ekibimiz    = JsonSınıfı.json_oku("data/ekibimiz.json")
        self._dergiler   = JsonSınıfı.json_oku("data/dergiler.json")
        self._haberler   = JsonSınıfı.json_oku("data/haberler.json")
        self.oku         = JsonSınıfı.json_oku("data/oku.json")

        self.ekibimiz_edit()
        self.dergiler_edit()
        self.haberler_edit()
        self.oku_edit()

    def ekibimiz_edit(self):
        for görev in self.ekibimiz["görevler"]:
            if self.ekibimiz["görevler"][görev]["_sorumlu"]:
                self.ekibimiz["görevler"][görev]["sorumlu"] = self.ekibimiz["members"][self.ekibimiz["görevler"][görev]["_sorumlu"]]["isim"]
            self.ekibimiz["görevler"][görev]["yardımcı"] = {}
            for yardımcı in self.ekibimiz["görevler"][görev]["_yardımcı"]:
                self.ekibimiz["görevler"][görev]["yardımcı"][yardımcı] = {
                    "isim": self.ekibimiz["members"][yardımcı]["isim"]
                }

    def dergiler_edit(self):
        self.dergiler = dict(
            reversed(
                list(self._dergiler.items())
            )
        )

    def haberler_edit(self):
        self.haberler = dict(
            reversed(
                list(self._haberler.items())
            )
        )

    def oku_edit(self):
        self.oku_listesi = list(
            self.oku.keys()
        )

AbsoluteSolver = _AbsoluteSolver()