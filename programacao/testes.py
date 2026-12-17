from decimal import Decimal
from questoes import (
    ordenar_protocolos, tempo_atendimento, encaminhar, importar_lote,
    maior_responsavel, duracao_media, reconciliar, estado_atual,
)
import unittest


class TestesQuestoes(unittest.TestCase):
    def test_01(self) -> None:
        self.assertEqual(ordenar_protocolos([(7,"normal"),(2,"alta"),(7,"alta"),(5,"normal"),(9,"alta")]), [2,9,7,5])
        self.assertFalse(ordenar_protocolos([]))

    def test_02(self) -> None:
        self.assertEqual(tempo_atendimento([("início",5),("pausa",12),("início",20)], 29.7), Decimal("16.7"))
        self.assertEqual(tempo_atendimento([], 29.7), 0)
        with self.assertRaises(ValueError):
            tempo_atendimento([("pausa", 12)], 29.7)
        self.assertEqual(tempo_atendimento([("início",5),("pausa",12)], 29.7), 7)

    def test_03(self) -> None:
        self.assertEqual(encaminhar(True, True, 60), "triagem")
        self.assertEqual(encaminhar(False, False, 48), "plantão")
        self.assertEqual(encaminhar(False, False, 47), "fila")
        self.assertEqual(encaminhar(False, True, 1), "plantão")

    def test_04(self) -> None:
        self.assertEqual(importar_lote(["12; Rede ","x;Email","15; ab ","18;VPN","19"]), ([12,18],[2,3,5]))
        self.assertEqual(importar_lote(["0;VPN","-1;VPN","１２;VPN"," 2;VPN","003;VPN"]), ([3],[1,2,3,4]))

    def test_11(self) -> None:
        self.assertEqual(maior_responsavel([(" Bia",10),("bia",5),("Ana",15),("Ana",-4)]), "ana")
        self.assertIsNone(maior_responsavel([("Ana",0)]))

    def test_12(self) -> None:
        self.assertEqual(duracao_media([10,None,5]), 7.5)
        self.assertEqual(duracao_media([0,None]), 0)
        self.assertIsNone(duracao_media([None]))

    def test_13(self) -> None:
        self.assertEqual(reconciliar([8,4,4,10,2],[4,7,7,2]), ([8,10],[7]))
        self.assertEqual(reconciliar([1,1],[1]), ([], []))

    def test_14(self) -> None:
        self.assertEqual(estado_atual([(3,10,"aberto"),(5,8,"aberto"),(3,15,"fechado"),(3,12,"pausado"),(5,8,"fechado")]), {3:"fechado",5:"fechado"})
        self.assertFalse(estado_atual([]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
