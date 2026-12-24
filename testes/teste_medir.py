import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ferramentas"))
import medir  # noqa: E402

M = "claude-opus-5-6"


def linha(i, modelo, stop="end_turn", esforco="medium"):
    return json.dumps({"type": "assistant", "effort": esforco,
                       "message": {"id": i, "model": modelo, "stop_reason": stop}})


class Teste(unittest.TestCase):
    def rodar(self, *linhas):
        with tempfile.TemporaryDirectory() as d:
            c = os.path.join(d, "s.jsonl")
            with open(c, "w") as f:
                f.write("\n".join(linhas))
            return medir.medir(medir.achar([d], 1), M)

    def test_sessao_normal(self):
        r = self.rodar(linha("a", M), linha("a", M), linha("b", M, esforco="max"))
        self.assertEqual((r["respostas"], r["trocas_no_meio"], r["recusas"]), (2, 0, 0))
        self.assertEqual(r["esforco"], {"medium": 1, "max": 1})

    def test_acha_troca(self):
        r = self.rodar(linha("a", M), linha("b", "claude-opus-5-5"))
        self.assertEqual(r["trocou_para"], {"claude-opus-5-5": 1})

    def test_subir_de_modelo_nao_e_troca(self):
        self.assertEqual(self.rodar(linha("a", "claude-opus-5-5"), linha("b", M))["trocas_no_meio"], 0)

    def test_aviso_sintetico_nao_esconde_troca(self):
        r = self.rodar(linha("a", M), linha("x", "<synthetic>"), linha("b", "claude-opus-5-5"))
        self.assertEqual(r["trocas_no_meio"], 1)

    def test_recusa_na_ultima_linha_da_mensagem(self):
        r = self.rodar(linha("a", M, None), linha("a", M, "refusal"), linha("a", M, "refusal"))
        self.assertEqual((r["respostas"], r["recusas"]), (1, 1))

    def test_linha_quebrada(self):
        self.assertEqual(self.rodar('{"type":"assistant"', linha("a", M))["respostas"], 1)

    def test_sem_modelo_nao_e_troca(self):
        for vazio in (None, "", "  "):
            self.assertEqual(self.rodar(linha("a", M), linha("b", vazio))["trocas_no_meio"], 0)

    def test_recusas_sem_id_contam_separadas(self):
        r = self.rodar(linha(None, M, "refusal"), linha(None, M, "refusal"))
        self.assertEqual((r["respostas"], r["recusas"]), (2, 2))

    def test_mensagem_malformada_nao_interrompe(self):
        r = self.rodar('{"type":"assistant","message":"x"}', linha("a", M))
        self.assertEqual(r["respostas"], 1)

    def test_falha_no_meio_da_leitura_nao_entra_na_soma(self):
        def quebra(_):
            yield {"repetida": False, "id": "a", "modelo": M, "recusa": True, "esforco": "low"}
            raise OSError
        with mock.patch.object(medir, "ler_arquivo", quebra):
            r = medir.medir(["x"], M)
        self.assertEqual((r["arquivos_com_erro"], r["respostas"], r["recusas"], r["esforco"]), (1, 0, 0, {}))


if __name__ == "__main__":
    unittest.main()
