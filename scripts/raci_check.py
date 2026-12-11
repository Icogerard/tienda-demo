"""Valida una matriz RACI: exactamente una A, al menos una R, valores válidos."""
import csv
import sys

VALIDOS = {"R", "A", "C", "I", "AR", "RA"}
DEV_DEBE_EJECUTAR = {"Escribir código seguro y pruebas de seguridad"}


def validar(ruta):
    errores = []
    with open(ruta, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    roles = [c for c in filas[0].keys() if c != "actividad"]
    for fila in filas:
        act = fila["actividad"]
        celdas = {r: fila[r].strip().upper() for r in roles}
        invalidas = [r for r, v in celdas.items() if v not in VALIDOS]
        if invalidas:
            errores.append(f"'{act}': valor inválido en {invalidas}")
        n_a = sum(1 for v in celdas.values() if "A" in v)
        n_r = sum(1 for v in celdas.values() if "R" in v)
        if n_a != 1:
            errores.append(f"'{act}': hay {n_a} responsables A (debe haber exactamente 1)")
        if n_r < 1:
            errores.append(f"'{act}': no tiene ningún R (alguien debe ejecutar)")
        if act in DEV_DEBE_EJECUTAR and "R" not in celdas.get("DEV", ""):
            errores.append(f"'{act}': DEV debe ser R o AR (quien lo construye, lo asegura)")
    return len(filas), errores


if __name__ == "__main__":
    ruta = sys.argv[1] if len(sys.argv) > 1 else "gobernanza/raci.csv"
    total, errores = validar(ruta)
    print(f"Actividades revisadas: {total}")
    for e in errores:
        print(f"[ERROR] {e}")
    print("RACI VÁLIDA" if not errores else f"RACI INVÁLIDA: {len(errores)} error(es)")
    sys.exit(1 if errores else 0)
