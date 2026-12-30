"""Resumen reproducible de dos series de ping. Solo lee el CSV adjunto."""
import csv
from pathlib import Path
from statistics import median, mean

DATA = Path(__file__).resolve().parents[1] / "assets" / "ping.csv"


def resumen(valores):
    return len(valores), min(valores), median(valores), mean(valores), max(valores)


def cargar():
    with DATA.open(encoding="utf-8", newline="") as fichero:
        filas = list(csv.DictReader(fichero))
    return {tipo: [int(fila[tipo]) for fila in filas]
            for tipo in ("wifi_ms", "ethernet_ms")}


if __name__ == "__main__":
    print("serie          n  min  mediana  media  max   (ms)")
    for nombre, datos in cargar().items():
        n, minimo, mediana, media, maximo = resumen(datos)
        print(f"{nombre:12} {n:3} {minimo:4} {mediana:8.1f} {media:6.1f} {maximo:4}")
