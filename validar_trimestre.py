"""Repete a avaliação de abril a junho com o CSV anual disponibilizado pelo ONS."""
import csv
import json
from datetime import datetime
from pathlib import Path
import argparse

from prever import avaliar

def segundo_trimestre(arquivo):
    serie = {}
    with arquivo.open(encoding="utf-8-sig", newline="") as f:
        for registro in csv.DictReader(f, delimiter=";"):
            instante = registro["din_instante"]
            if registro["id_subsistema"] == "SE" and "2024-03-04" <= instante < "2024-07-01":
                h = datetime.fromisoformat(instante)
                if h in serie:
                    raise ValueError(f"Hora duplicada: {h}")
                serie[h] = float(registro["val_cargaenergiahomwmed"])
    resultado = avaliar(serie)
    if (resultado["inicio"], resultado["fim"], resultado["dias"]) != ("2024-04-01", "2024-06-30", 91):
        raise ValueError("O arquivo precisa cobrir integralmente o período de histórico e avaliação")
    return resultado

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("anual", type=Path)
    print(json.dumps(segundo_trimestre(cli.parse_args().anual), indent=2))
