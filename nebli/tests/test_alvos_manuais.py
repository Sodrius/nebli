import unittest
from nebli.kenhub.alvos_manuais import validar
class AlvosTests(unittest.TestCase):
 def test_reprova_seta_no_distrator(self):
  alvo={'alvo_bbox':[525,398,545,432]}
  with self.assertRaises(ValueError):validar(alvo,[301.8,412.8])
  validar(alvo,[535,412])
