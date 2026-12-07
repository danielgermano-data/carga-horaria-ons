import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class EntradaCLI(unittest.TestCase):
    def test_nan_gera_erro_de_entrada(self):
        with tempfile.TemporaryDirectory() as pasta:
            csv = Path(pasta) / "invalido.csv"
            csv.write_text("instante,carga_mwmed\n2024-01-01 00:00:00,NaN\n", encoding="utf-8")
            exe = Path(__file__).with_name("prever.py")
            proc = subprocess.run([sys.executable, str(exe), "--dados", str(csv)], capture_output=True)
            self.assertEqual(proc.returncode, 2)
            self.assertNotIn(b"Traceback", proc.stderr)
