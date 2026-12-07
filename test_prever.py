import unittest
from datetime import datetime
from prever import DADOS, avaliar, carregar, prever_dia

class Previsao(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.serie = carregar(DADOS)

    def test_previsao_independe_do_futuro(self):
        dia = "2024-03-03"
        passado = {k: v for k, v in self.serie.items() if k < datetime.fromisoformat(dia)}
        p = prever_dia(passado, dia)
        self.assertEqual(p, prever_dia(self.serie, dia))
        self.assertEqual(len(p), 24)
        self.assertEqual(p[12]["semana_anterior"], passado[datetime(2024, 2, 25, 12)])

    def test_avaliacao(self):
        r = avaliar(self.serie)
        self.assertEqual((r["dias"], r["fim"]), (63, "2024-03-31"))
        self.assertGreater(min(r["mae_mwmed"].values()), 0)

    def test_hora_faltante(self):
        serie = self.serie.copy()
        del serie[datetime(2024, 2, 1)]
        with self.assertRaises(ValueError):
            avaliar(serie)
