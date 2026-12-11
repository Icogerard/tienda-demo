"""Prioriza el registro de riesgos: puntaje = probabilidad x impacto."""
import csv


def nivel(p):
    if p >= 15:
        return "Crítico"
    if p >= 8:
        return "Alto"
    if p >= 4:
        return "Medio"
    return "Bajo"


with open("gobernanza/riesgos.csv", newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))

for r in filas:
    r["puntaje"] = int(r["probabilidad"]) * int(r["impacto"])
filas.sort(key=lambda r: (-r["puntaje"], r["id"]))

print(f"{'ID':<6}{'Pts':>4}  {'Nivel':<9}{'Estado':<10}{'Dueño':<6}Riesgo")
for r in filas:
    print(f"{r['id']:<6}{r['puntaje']:>4}  {nivel(r['puntaje']):<9}{r['estado']:<10}{r['dueno']:<6}{r['riesgo']}")

abiertos = [r for r in filas if r["estado"] == "Abierto"]
print(f"\nRiesgos abiertos: {len(abiertos)} | Exposición abierta: {sum(r['puntaje'] for r in abiertos)}")
print("Sin dueño asignado:", [r["id"] for r in filas if not r["dueno"].strip()] or "ninguno")
