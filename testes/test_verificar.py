import copy
import json
import unittest
from pathlib import Path

from kit.verificar import CONTROLES, ETAPAS, avaliar


class FichaTest(unittest.TestCase):
    def setUp(self):
        caminho = Path(__file__).resolve().parents[1] / "kit/casos/relatorio-completo.json"
        self.ficha = json.loads(caminho.read_text(encoding="utf-8"))

    def test_completa_encaminha(self):
        self.assertEqual(avaliar(self.ficha), ("ENCAMINHAR AO RESPONSÁVEL", [], 0))

    def test_cada_evidencia_pode_bloquear(self):
        for grupo, campos in (("etapas", ETAPAS), ("controles", CONTROLES)):
            for campo in campos:
                with self.subTest(grupo=grupo, campo=campo):
                    ficha = copy.deepcopy(self.ficha)
                    esperado = ("AGUARDA EVIDÊNCIAS", [f"{grupo}.{campo}"], 1)
                    ficha[grupo][campo] = "  "
                    self.assertEqual(avaliar(ficha), esperado)
                    del ficha[grupo][campo]
                    self.assertEqual(avaliar(ficha), esperado)

    def test_limite_operacional(self):
        self.ficha["limite_operacional"] = ""
        self.assertEqual(avaliar(self.ficha)[1], ["limite_operacional"])

    def test_acao_com_aprovacao_previa_em_alto_nivel(self):
        self.ficha["exige_aprovacao_previa"] = True
        for nivel in ("AL4", "AL5"):
            with self.subTest(nivel=nivel):
                self.ficha["nivel_proposto"] = nivel
                self.assertEqual(avaliar(self.ficha)[0], "MANTER APROVAÇÃO PRÉVIA")

    def test_al3_pode_manter_aprovacao(self):
        self.ficha.update(nivel_proposto="AL3", exige_aprovacao_previa=True)
        self.assertEqual(avaliar(self.ficha), ("AL5 FORA DO ESCOPO", [], 0))

    def test_campo_invalido(self):
        self.ficha["exige_aprovacao_previa"] = "false"
        with self.assertRaises(ValueError):
            avaliar(self.ficha)


if __name__ == "__main__":
    unittest.main()
