"""Gera o recorte a partir do CSV anual publicado pelo ONS."""
import csv
import sys
from pathlib import Path

DESTINO = Path(__file__).resolve().parent / "dados" / "carga.csv"

def preparar(origem):
    with origem.open(encoding="utf-8-sig", newline="") as entrada, DESTINO.open("w", encoding="utf-8", newline="") as saida:
        escritor = csv.writer(saida)
        escritor.writerow(["instante", "carga_mwmed"])
        for linha in csv.DictReader(entrada, delimiter=";"):
            instante = linha["din_instante"]
            if linha["id_subsistema"] == "SE" and "2024-01-01" <= instante < "2024-04-01":
                escritor.writerow([instante, linha["val_cargaenergiahomwmed"]])

if __name__ == "__main__":
    preparar(Path(sys.argv[1]))
