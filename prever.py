import argparse
import csv
import json
import math
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from statistics import mean

DADOS = Path(__file__).resolve().parent / "dados" / "carga.csv"

def carregar(arquivo):
    serie = {}
    with arquivo.open(encoding="utf-8", newline="") as f:
        for linha in csv.DictReader(f):
            hora = datetime.fromisoformat(linha["instante"])
            valor = float(linha["carga_mwmed"])
            if hora in serie or not math.isfinite(valor):
                raise ValueError(f"Observação inválida em {hora}")
            serie[hora] = valor
    return serie

def prever_dia(serie, dia):
    inicio = datetime.fromisoformat(dia + "T00:00")
    previsoes = []
    for h in range(24):
        hora = inicio + timedelta(hours=h)
        semanas = [serie[hora - timedelta(weeks=i)] for i in range(1, 5)]
        previsoes.append({"instante": hora.isoformat(), "semana_anterior": semanas[0],
                          "media_quatro_semanas": mean(semanas)})
    return previsoes

def avaliar(serie):
    horas = sorted(serie)
    if not horas or len(horas) != (horas[-1] - horas[0]) // timedelta(hours=1) + 1:
        raise ValueError("O histórico precisa ter horas consecutivas")
    if horas[0].hour != 0 or horas[-1].hour != 23:
        raise ValueError("O histórico precisa conter dias completos")
    datas = sorted({h.date() for h in horas if h >= horas[0] + timedelta(weeks=4)})
    erros = defaultdict(list)
    por_hora = defaultdict(list)
    for dia in datas:
        for p in prever_dia(serie, dia.isoformat()):
            h = datetime.fromisoformat(p["instante"])
            for modelo in ("semana_anterior", "media_quatro_semanas"):
                erro = abs(p[modelo] - serie[h])
                erros[modelo].append(erro)
                if modelo == "media_quatro_semanas":
                    por_hora[h.hour].append(erro)
    if not por_hora:
        raise ValueError("Histórico insuficiente para a avaliação")
    return {"inicio": datas[0].isoformat(), "fim": datas[-1].isoformat(), "dias": len(datas),
            "mae_mwmed": {k: round(mean(v), 2) for k, v in erros.items()},
            "hora_com_maior_erro_da_media": max(por_hora, key=lambda h: mean(por_hora[h]))}

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description="Previsão diária e avaliação cronológica da carga")
    cli.add_argument("--dia", help="Prever 24 horas para uma data AAAA-MM-DD")
    cli.add_argument("--dados", type=Path, default=DADOS)
    args = cli.parse_args()
    try:
        serie = carregar(args.dados)
        print(json.dumps(prever_dia(serie, args.dia) if args.dia else avaliar(serie), indent=2))
    except (KeyError, ValueError, OSError, csv.Error) as erro:
        cli.exit(2, f"Histórico incompatível com o período solicitado: {erro}\n")
